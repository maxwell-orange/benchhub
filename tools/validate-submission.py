"""Offline checker for the five bundled, flat BenchHub 1.0 schemas. Python 3.10+."""
import json
import math
import os
import re
import sys
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit

KINDS = ("benchmark", "model", "report", "score", "leaderboard")
SCHEMAS = Path(__file__).resolve().parents[1] / "schemas"
LIMIT = 65536
TYPES = {"number": (int, float, Decimal), "string": (str,), "boolean": (bool,), "null": (type(None),)}


class Invalid(ValueError):
    """Messages identify fields without echoing submitted values."""


def unique(pairs):
    record = {}
    for key, value in pairs:
        if key in record:
            raise Invalid(f"{key if key.isidentifier() and key.isascii() else '$'}: 删除重复键 / remove duplicate key")
        record[key] = value
    return record


def parse(raw):
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                          parse_float=Decimal, parse_constant=Decimal)
    except json.JSONDecodeError as exc:
        raise Invalid(f"$: 修正 JSON / fix JSON at {exc.lineno}:{exc.colno}") from exc
    except Invalid:
        raise
    except (ValueError, RecursionError, InvalidOperation) as exc:
        raise Invalid("$: 使用 UTF-8 和有限数字，避免深层嵌套 / use plain UTF-8 JSON") from exc


def check_field(key, value, rule):
    if "const" in rule and value != rule["const"]:
        raise Invalid(f"{key}: 请使用 / expected {rule['const']}")
    if "enum" in rule and value not in rule["enum"]:
        raise Invalid(f"{key}: 请选择 / choose " + ", ".join(rule["enum"]))
    kinds = rule.get("type", [])
    if isinstance(kinds, str):
        kinds = [kinds]
    if kinds and not any(type(value) in TYPES[t] for t in kinds):
        raise Invalid(f"{key}: 类型应为 / expected {' or '.join(kinds)}")
    if value is None:
        return
    if rule.get("type") == "number":
        try:
            finite = math.isfinite(value) and (not value or float(value) != 0)
        except (OverflowError, ValueError):
            finite = False
        if not finite:
            raise Invalid(f"{key}: 请用有限数值 / use a finite, representable number")
    if type(value) is str:
        if key == "source_location" and (not any(c.isalnum() for c in value)
                                         or value.strip().casefold() in {"n/a", "unknown", "未知", "待核实"}):
            raise Invalid("source_location: 给出表号、行列或章节 / identify a table, cell or section")
        if len(value) > rule.get("maxLength", LIMIT) or re.search(r"[\x00-\x1f\x7f\ud800-\udfff]", value):
            raise Invalid(f"{key}: 缩短并使用单行可读文本 / shorten or remove control characters")
        if "pattern" in rule and not re.search(rule["pattern"], value):
            tip = {"uri": "无凭证、查询或片段的 HTTPS 地址 / clean HTTPS URL",
                   "date": "YYYY-MM-DD"}.get(rule.get("format"), "非空文本 / nonblank text")
            raise Invalid(f"{key}: 请填 / expected {tip}")
        if rule.get("format") == "date":
            try:
                date.fromisoformat(value)
            except ValueError as exc:
                raise Invalid(f"{key}: 请核对日期 / use a valid calendar date") from exc
        if rule.get("format") == "uri":
            host = urlsplit(value).hostname
            if (not host or len(host) > 253 or host.endswith((".local", ".localhost", ".internal"))
                    or re.search(r"%(?![a-fA-F0-9]{2})|[^\x21-\x7e]|[<>\"{}|^]|\[|\]", value)):
                raise Invalid(f"{key}: 使用公开 HTTPS 链接并编码路径 / use a public, encoded HTTPS URL")


def validate(record):
    if not isinstance(record, dict):
        raise Invalid("$: 每个文件只提交一个 JSON 对象 / one object per file")
    kind = record.get("kind")
    if kind not in KINDS:
        raise Invalid("kind: 请选择 / choose " + ", ".join(KINDS))
    # Never follow URIs, $ref or schema locations in the input.
    schema = json.loads((SCHEMAS / (kind + ".schema.json")).read_text(encoding="utf-8"))
    extra = record.keys() - schema["properties"].keys()
    if extra:
        field = min(extra)
        label = field if re.fullmatch(r"[$a-zA-Z_][\w$-]{0,48}", field) else "$"
        raise Invalid(f"{label}: 删除未定义字段 / remove unknown field")
    for key in schema["required"]:
        if key not in record:
            raise Invalid(f"{key}: 补充必填字段 / required")
    for key, value in record.items():
        check_field(key, value, schema["properties"][key])
    for branch in schema.get("allOf", []):
        if all(record.get(k) == spec["const"] for k, spec in branch["if"]["properties"].items()):
            then = branch["then"]
            for key in then.get("required", []):
                if key not in record:
                    raise Invalid(f"{key}: 补充待核实原因 / explain unknown date")
            for key, limits in then.get("properties", {}).items():
                lo, hi = limits["minimum"], limits.get("maximum")
                if record[key] < lo or (hi is not None and record[key] > hi):
                    raise Invalid(f"{key}: {record['unit']} 范围 / range {lo}..{hi if hi is not None else '+∞'}")
    return record


def read_local(arg):
    if arg.startswith(("//", "\\\\")) or "://" in arg:
        raise OSError
    path = Path(arg)
    if path.suffix.lower() != ".json" or (os.name == "nt" and path.anchor.startswith("\\\\")):
        raise OSError
    if path.is_symlink() or not path.is_file():
        raise OSError
    with path.open("rb") as file:
        raw = file.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise Invalid("$: 仅限 64 KiB / reduce file size")
    return parse(raw)


def main(args):
    # Local study needs no declaration. This optional preflight records nothing.
    submit = "--for-submission"
    confirm = "--confirm-18"
    if submit in args or confirm in args:
        if args[:2] != [submit, confirm] or submit in args[2:] or confirm in args[2:]:
            print("投稿仅限年满 18 周岁者。请本人确认，否则停止。"
                  " / Submissions require personal confirmation of age 18 or older. "
                  "--for-submission --confirm-18", file=sys.stderr)
            return 2
        args = args[2:]
    if not args:
        print("用法 / Usage: python -B validate-submission.py [--for-submission --confirm-18] file.json [file.json ...]", file=sys.stderr)
        return 2
    status, seen = 0, {}
    for index, arg in enumerate(args, 1):
        try:
            row = validate(read_local(arg))
            key = tuple(sorted((k, v) for k, v in row.items() if k not in ("synthetic", "value")))
            if key in seen:
                prev, value = seen[key]
                label = ("value: 同一证据分数冲突 / conflicting score" if value != row.get("value")
                         else "$: 删除重复投稿 / remove duplicate")
                raise Invalid(f"{label} (#{prev})")
            seen[key] = (index, row.get("value"))
        except Invalid as exc:
            status = max(status, 1)
            print(f"#{index} {exc}", file=sys.stderr)
        except (OSError, ValueError):
            status = 2
            print(f"#{index} 无法读取，请检查本地 .json 文件和配套格式 / check local files", file=sys.stderr)
        else:
            print(f"#{index} 格式通过。投稿限 18 周岁以上（含），另核对原表与授权 / Valid format. Verify the source and rights. Submissions 18+ only.")
    return status


if __name__ == "__main__":
    for output in (sys.stdout, sys.stderr):
        if hasattr(output, "reconfigure"):
            output.reconfigure(errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
