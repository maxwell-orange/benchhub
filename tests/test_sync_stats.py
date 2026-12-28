"""Offline statistics contract and bare-Git tests. All writes stay in temporary clones."""
from email.message import Message
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import stats_format as fmt
import sync_stats as sync


def sample(**kwargs):
    return dict(dict(schema=1, series=2345, reports=5002, scores=40001, sourceUrls=987,
                     publishedAt="2030-01-01T00:01:00+08:00"), **kwargs)


class Contract(unittest.TestCase):
    def test_schedule_and_public_scope(self):
        flow = (ROOT / ".github/workflows/sync-stats.yml").read_text(encoding="utf-8")
        self.assertIn("17 */6 * * *", flow)
        self.assertIn("workflow_dispatch:", flow)
        self.assertNotIn("pull_request", flow)
        self.assertNotIn("secrets.", flow)
        self.assertNotIn("--force", flow)
        self.assertIn("github.repository == 'maxwell-orange/benchhub'", flow)
        self.assertIn("github.ref == 'refs/heads/main'", flow)
        self.assertIn("git rev-parse FETCH_HEAD", flow)
        self.assertEqual(flow.count("github.token"), 1)
        self.assertLess(flow.index("sync_stats.py verify"), flow.index("github.token"))
        self.assertEqual(fmt.FILES, ("README.md", "README_EN.md"))

    def test_both_templates_preserve_outside_bytes(self):
        for name in fmt.FILES:
            initial = (ROOT / name).read_bytes()
            for original in (initial, initial.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")):
                left, _, right = fmt.parse(name, original)
                result = fmt.replace(name, original, sample())
                before, item, after = fmt.parse(name, result)
                self.assertEqual((before, after), (left, right))
                self.assertEqual(item["scores"], 40001)
                self.assertEqual(item["publishedAt"], "2030-01-01")
                self.assertEqual(fmt.replace(name, result, sample()), result)

    def test_damaged_or_ambiguous_regions(self):
        name = fmt.FILES[0]
        data = (ROOT / name).read_bytes()
        for broken in (data + fmt.END, data.replace(fmt.START, b""), data.replace(fmt.END, b""),
                       data.replace(b"<table>", b"<table>hand edit", 1), data + data):
            with self.assertRaises(ValueError):
                fmt.replace(name, broken, sample())

    def test_reject_bad_payloads(self):
        for data in (sample(scores=True), sample(reports="12"), sample(scores=-1), sample(extra="not allowed"),
                     sample(series=0), sample(schema=True), sample(series=10**10), sample(reports=986),
                     sample(scores=4999), sample(publishedAt="2026-02-29T00:00:00+08:00"),
                     sample(publishedAt="2026-01-01T00:00:00Z"), None, []):
            with self.assertRaises(ValueError):
                fmt.decode(json.dumps(data).encode())
        with self.assertRaises(ValueError):
            fmt.decode(b'{"scores": 40001, ' + json.dumps(sample()).encode()[1:])
        with self.assertRaises(ValueError):
            fmt.decode(b" " * 1025 + json.dumps(sample()).encode())

    @patch("sync_stats.HTTPSConnection")
    def test_fixed_https_no_redirect_or_future(self, connect):
        response = connect.return_value.getresponse.return_value
        response.headers = Message()
        response.headers["Content-Type"] = "application/json"
        response.read.return_value = json.dumps(sample()).encode()
        for status in (301, 403, 503):
            response.status = status
            with self.assertRaises(ValueError):
                sync.fetch()
        response.status = 200
        with patch("sync_stats.time.time", return_value=0), self.assertRaises(ValueError):
            sync.fetch()
        with patch("sync_stats.time.time", return_value=2000000000):
            self.assertEqual(sync.fetch(), sample())
        connect.assert_called_with("benchhub.wiki", timeout=8)
        self.assertEqual(connect.return_value.request.call_args.args[:2], ("GET", "/api/public/stats"))
        response.headers.replace_header("Content-Type", "text/html")
        with self.assertRaises(ValueError):
            sync.fetch()


class Repository(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.remote = root / "receive.git"
        self.repo = root / "checkout"
        self.repo.mkdir()
        switch = patch.object(sync, "ROOT", self.repo)
        switch.start()
        self.addCleanup(switch.stop)
        self.git("init", "--bare", "-b", "main", str(self.remote))
        self.git("init", "-b", "main")
        self.git("config", "core.autocrlf", "false")
        self.git("config", "user.name", "Local test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        for name in fmt.FILES:
            shutil.copyfile(ROOT / name, self.repo / name)
        self.git("add", "--", *fmt.FILES)
        self.git("commit", "-m", "fixture")
        self.git("remote", "add", "origin", str(self.remote))
        self.git("push", "origin", "HEAD:refs/heads/main")

    def git(self, *args, check=True):
        return subprocess.run(["git", *args], cwd=self.repo, check=check, capture_output=True)

    def test_push_readback_noop_and_race(self):
        self.assertEqual(sync.prepare(sample()), 2)
        sync.verify(sample(), sample())
        self.git("commit", "-m", "statistics")
        self.git("push", "origin", "HEAD:refs/heads/main")
        reader = self.repo.parent / "reader"
        self.git("clone", "-c", "core.autocrlf=false", str(self.remote), str(reader))
        for name in fmt.FILES:
            self.assertEqual((reader / name).read_bytes(), sync.git("show", "HEAD:" + name))
        self.assertEqual(sync.prepare(sample()), 0)
        sync.verify(sample(), sample())
        self.git("commit", "--allow-empty", "-m", "concurrent maintainer")
        self.git("push", "origin", "main")
        other = dict(sample(), scores=40002)
        with patch.object(sync, "ROOT", reader):
            self.assertEqual(sync.prepare(other), 2)
            sync.verify(other, other)
            sync.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                     "-c", "commit.gpgsign=false", "commit", "-m", "stale")
            p = self.git("-C", str(reader), "push", "origin", "HEAD:refs/heads/main", check=False)
            self.assertNotEqual(p.returncode, 0)
        self.assertEqual(sync.git("rev-parse", "HEAD"), sync.git("--git-dir=" + str(self.remote), "rev-parse", "main"))

    def test_invalid_second_readme_causes_no_partial_write(self):
        invalid = self.repo / fmt.FILES[1]
        invalid.write_bytes(invalid.read_bytes() + fmt.START)
        self.git("commit", "-am", "intentional invalid fixture")
        with self.assertRaises(ValueError):
            sync.prepare(sample())
        self.assertEqual(sync.git("status", "--porcelain"), b"")

    def test_recheck_and_unrelated_edits_fail_closed(self):
        sync.prepare(sample())
        with self.assertRaises(ValueError):
            sync.verify(sample(), sample(scores=41000))
        extra = self.repo / "unrelated.txt"
        extra.write_text("unchanged by sync", encoding="utf-8")
        self.git("add", "unrelated.txt")
        with self.assertRaises(ValueError):
            sync.verify(sample(), sample())
        self.git("restore", "--staged", "unrelated.txt")
        path = self.repo / fmt.FILES[0]
        path.write_bytes(path.read_bytes() + b"extra paragraph\n")
        self.git("add", fmt.FILES[0])
        with self.assertRaises(ValueError):
            sync.verify(sample(), sample())

    def test_older_publication_day_is_not_accepted(self):
        with self.assertRaises(ValueError):
            sync.prepare(sample(publishedAt="2001-01-02T01:02:03+08:00"))


if __name__ == "__main__":
    unittest.main()
