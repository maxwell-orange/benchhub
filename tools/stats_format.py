"""Public README statistics contract v1. Pure functions, no network or storage."""
from datetime import date, datetime
import json
import re

FILES = ("README.md", "README_EN.md")
FIELDS = ("series", "reports", "scores", "sourceUrls")
START = b"<!-- benchhub:stats:start -->"
END = b"<!-- benchhub:stats:end -->"
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
MAX_README = 128 * 1024


def _unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


def decode(data):
    if not 0 < len(data) <= 1024:
        raise ValueError("invalid response size")
    item = json.loads(data.decode("utf-8"), object_pairs_hook=_unique)
    if (type(item) is not dict or set(item) != {"schema", "publishedAt", *FIELDS}
            or type(item["schema"]) is not int or item["schema"] != 1):
        raise ValueError("unexpected fields or schema")
    stamp = item["publishedAt"]
    if (type(stamp) is not str or not re.fullmatch(r"20[0-9]{2}-[0-9]{2}-[0-9]{2}T[0-9:]{8}\+08:00", stamp)
            or datetime.fromisoformat(stamp).isoformat() != stamp):
        raise ValueError("invalid publication timestamp")
    check_counts(item)
    return item


def check_counts(item):
    if not all(type(item[k]) is int and 0 < item[k] < 10**10 for k in FIELDS):
        raise ValueError("invalid count")
    if not item["sourceUrls"] <= item["reports"] <= item["scores"]:
        raise ValueError("inconsistent counts")


def _layout(filename):
    if filename not in FILES:
        raise ValueError("unexpected filename")
    zh = filename == FILES[0]
    labels = (("基准系列", "报告记录", "模型成绩") if zh else
              ("Benchmark<br>families", "Report<br>records", "Model<br>scores"))
    heading = "h2" if zh else "h3"
    link = "收录快照" if zh else "Catalog snapshot"
    unit = "个来源链接" if zh else "source URLs"
    cells = "\n".join(
        f'      <td align="center" width="280"><{heading}>{{{key}}}</{heading}>{label}<br><br></td>'
        for key, label in zip(FIELDS, labels))
    return ('<div align="center">\n  <table>\n    <tr>\n' + cells +
            '\n    </tr>\n  </table>\n  <p><sub><a href="https://benchhub.wiki/overview">' +
            link + '</a> · {day} · {sourceUrls} ' + unit + '</sub></p>\n</div>')


def render(filename, item):
    check_counts(item)
    day = date.fromisoformat(item["publishedAt"][:10])
    label = (f"{day.year} 年 {day.month} 月 {day.day} 日" if filename == FILES[0]
             else f"{day.day} {MONTHS[day.month - 1]} {day.year}")
    return _layout(filename).format(day=label, **{k: f"{item[k]:,}" for k in FIELDS})


def parse(filename, content):
    # A manually edited or moved marker must never turn arbitrary prose into a write target.
    if len(content) > MAX_README or content.count(START) != 1 or content.count(END) != 1:
        raise ValueError("expected one marked block")
    before, _, remaining = content.partition(START)
    body, sep, after = remaining.partition(END)
    if not sep or (before and not before.endswith(b"\n")) or (after and not after.startswith((b"\n", b"\r\n"))):
        raise ValueError("invalid marker placement")
    nl = b"\r\n" if body.startswith(b"\r\n") else b"\n"
    if not (body.startswith(nl) and body.endswith(nl)):
        raise ValueError("markers must have their own lines")
    template = re.escape(_layout(filename))
    for key in FIELDS:
        template = template.replace(re.escape("{" + key + "}"), f"(?P<{key}>[0-9,]{{1,13}})")
    template = template.replace(re.escape("{day}"), r"(?P<day>[0-9A-Za-z 年月日]{8,20})")
    matched = re.fullmatch(template, body[len(nl):-len(nl)].replace(nl, b"\n").decode("utf-8"))
    if not matched:
        raise ValueError("modified statistics template")
    if filename == FILES[0]:
        day = datetime.strptime(matched["day"], "%Y 年 %m 月 %d 日").date()
    else:
        d, m, y = matched["day"].split()
        day = date(int(y), MONTHS.index(m) + 1, int(d))
    numbers = {k: int(matched[k].replace(",", "")) for k in FIELDS}
    stored = dict(numbers, publishedAt=day.isoformat())
    if render(filename, stored) != matched[0]:
        raise ValueError("noncanonical block")
    return before + START + nl, stored, nl + END + after


def replace(filename, content, item):
    prefix, _, suffix = parse(filename, content)
    nl = b"\r\n" if prefix.endswith(b"\r\n") else b"\n"
    return prefix + render(filename, item).encode("utf-8").replace(b"\n", nl) + suffix
