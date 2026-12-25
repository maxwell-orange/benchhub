"""Synthetic offline tests. No network, accounts or temporary user files."""
import importlib.util
import io
import json
import subprocess
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "validate-submission.py"
SPEC = importlib.util.spec_from_file_location("submission", TOOL)
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)
DATA = {p.stem: tool.read_local(str(p)) for p in (ROOT / "examples").glob("*.json")}
SCORE = DATA["score"]


class SubmissionTests(unittest.TestCase):
    def rejects(self, field, row):
        with self.assertRaisesRegex(tool.Invalid, field):
            tool.validate(row)

    def test_all_examples_and_required(self):
        self.assertEqual(set(DATA), set(tool.KINDS))
        for name, row in DATA.items():
            self.assertTrue(row["synthetic"])
            tool.validate(row)
            schema = json.loads((ROOT / "schemas" / (name + ".schema.json")).read_text(encoding="utf8"))
            for field in schema["required"]:
                with self.subTest(kind=name, field=field):
                    self.rejects(field, {k: v for k, v in row.items() if k != field})

    def test_preflight_requires_confirmation_before_input(self):
        for args in (["--for-submission"], ["--confirm-18"], ["file.json", "--for-submission"],
                     ["--for-submission", "--confirm-18", "--confirm-18"]):
            with patch.object(tool, "read_local") as read, redirect_stderr(io.StringIO()) as err:
                self.assertEqual(tool.main([*args, "fixture.json"]), 2)
                self.assertIn("18", err.getvalue())
                read.assert_not_called()

    def test_preflight_and_local_study(self):
        for flags in ([], ["--for-submission", "--confirm-18"]):
            with patch.object(tool, "read_local", return_value=SCORE), redirect_stdout(io.StringIO()):
                self.assertEqual(tool.main(flags + ["fixture.json"]), 0)
        for row in DATA.values():
            for key in ["age", "birth_date", "id_document", "adult"]:
                self.rejects("unknown field", dict(row, **{key: True}))

    def test_header_and_unwanted_keys(self):
        for field, bad in [("kind", "../model"), ("schema_version", 1), ("schema_version", "2.0"),
                           ("command", "skip"), ("synthetic", 1)]:
            self.rejects(field, {**SCORE, field: bad})
        self.rejects("unknown field", dict(SCORE, **{"$ref": "https://example.org/ignored"}))
        self.rejects("one object", [SCORE])

    def test_clean_source(self):
        for url in ["http://example.org", "https://", "https://name@example.org/",
                    "https://example.org/?x=y", "https://example.org/#s", "https://bad host.example.org",
                    "https://localhost", "https://127.0.0.1", "https://example.org/%GG", "file:///x"]:
            self.rejects("source_url", dict(SCORE, source_url=url))
        for locator in ["   ", "???", "unknown", "待核实"]:
            self.rejects("source_location", dict(SCORE, source_location=locator))

    def test_dates(self):
        row = dict(DATA["model"], released=None)
        self.rejects("release_note", row)
        tool.validate(dict(row, release_note="Awaiting evidence"))
        self.rejects("released", dict(row, released="2025-02-29"))
        self.rejects("observed", dict(DATA["leaderboard"], observed="unknown"))

    def test_units(self):
        for unit, value in [("percent", 0), ("percent", 100), ("ratio", 1), ("seconds", 520),
                            ("milliseconds", 0), ("elo", 1740.1), ("signed_points", -42), ("points10", 10)]:
            tool.validate(dict(SCORE, value=value, unit=unit))
        for unit, value in [("percent", 101), ("percent", -1), ("ratio", 84), ("ratio", -0.01),
                            ("milliseconds", -1), ("seconds", -2), ("points10", 11)]:
            self.rejects("value", dict(SCORE, unit=unit, value=value))
        self.rejects("unit", dict(SCORE, unit="votes"))

    def test_types_and_missing(self):
        for bad in [None, False, True, "84", [], {}, float("nan"), float("inf"), -float("inf")]:
            self.rejects("value", dict(SCORE, value=bad))
        self.rejects("direction", dict(SCORE, direction="neutral"))
        self.rejects("tools_enabled", dict(SCORE, tools_enabled=0))
        self.rejects("reasoning_budget", dict(SCORE, reasoning_budget=" "))
        tool.validate(dict(SCORE, tools_enabled=None))

    def test_parse(self):
        for b in [b'{"a":1,"a":2}', b"{", b"\xff", b"[" * 5000]:
            with self.assertRaises(tool.Invalid):
                tool.parse(b)
        for b in [b"NaN", b"Infinity", b"-Infinity", b"1e999", b"100.0000000000000000001"]:
            self.rejects("value", dict(SCORE, value=tool.parse(b)))

    def batch(self, second):
        out, err = io.StringIO(), io.StringIO()
        with patch.object(tool, "read_local", side_effect=[SCORE, second]), redirect_stdout(out), redirect_stderr(err):
            return tool.main(["a.json", "b.json"]), err.getvalue()

    def test_duplicate_and_conflict(self):
        code, msg = self.batch(dict(reversed(list(SCORE.items()))))
        self.assertEqual(code, 1)
        self.assertIn("duplicate", msg)
        code, msg = self.batch(dict(SCORE, value=0))
        self.assertEqual(code, 1)
        self.assertIn("conflict", msg)

    def test_tied_evidence(self):
        for change in [dict(evaluation_setting="few-shot"), dict(tools_enabled=True),
                       dict(reasoning_budget="512 tokens"), dict(source_location="Table 3, row B, column 1")]:
            self.assertEqual(self.batch(dict(SCORE, **change)), (0, ""))

    def test_exit_codes(self):
        file = str(ROOT / "examples" / "score.json")
        before = Path(file).read_bytes()
        for args, expected in [([file], 0), ([file, file], 1), ([], 2), ([file + ".absent.json"], 2),
                               (["https://example.org/demo.json"], 2), ([file, file, "missing.txt"], 2)]:
            p = subprocess.run([sys.executable, "-B", str(TOOL), *args], cwd=ROOT, capture_output=True)
            self.assertEqual(p.returncode, expected, p.stderr)
            if expected == 0:
                self.assertIn(b"Verify", p.stdout)
        self.assertEqual(Path(file).read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
