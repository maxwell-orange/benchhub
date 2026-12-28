"""Run only on a clean checkout of the public main branch. No persistent credentials."""
from datetime import datetime
from http.client import HTTPSConnection, HTTPException
import json
from pathlib import Path
import subprocess
import sys
import time

from stats_format import FILES, decode, replace, parse

ROOT = Path(__file__).resolve().parents[1]


def fetch():
    # Never follow redirects or accept a login page, even if the host returns status 200.
    conn = HTTPSConnection("benchhub.wiki", timeout=8)
    try:
        conn.request("GET", "/api/public/stats", headers={
            "Accept": "application/json", "Cache-Control": "no-cache",
            "User-Agent": "BenchHub-community-stats/1"})
        response = conn.getresponse()
        if response.status != 200 or response.headers.get_content_type() != "application/json":
            raise ValueError("unexpected response")
        data = response.read(1025)
        item = decode(data)
        if datetime.fromisoformat(item["publishedAt"]).timestamp() > time.time() + 300:
            raise ValueError("future publication")
        return item
    finally:
        conn.close()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, stderr=subprocess.DEVNULL)


def plan(item):
    output = {}
    for name in FILES:
        original = git("show", "HEAD:" + name)
        if parse(name, original)[1]["publishedAt"] > item["publishedAt"][:10]:
            raise ValueError("older snapshot")
        result = replace(name, original, item)
        if result != original:
            output[name] = result
    return output


def prepare(item):
    if git("status", "--porcelain", "--untracked-files=no"):
        raise ValueError("dirty checkout")
    changes = plan(item)  # Validate both before touching either.
    for filename, content in changes.items():
        (ROOT / filename).write_bytes(content)
    if changes:
        git("add", "--", *FILES)
    return len(changes)


def verify(item, current):
    if item != current:
        raise ValueError("publication changed")
    changes = plan(item)
    names = git("diff", "--cached", "--no-renames", "--name-only", "-z").split(b"\0")[:-1]
    if set(names) != {name.encode() for name in changes} or git("diff", "--name-only"):
        raise ValueError("unexpected file change")
    for name, expected in changes.items():
        # A mode change, filter, line-ending conversion or an extra edit must fail closed.
        if (git("show", ":" + name) != expected or
                git("ls-files", "-s", "--", name).split()[0] != b"100644" or
                git("ls-tree", "HEAD", "--", name).split()[0] != b"100644"):
            raise ValueError("unexpected staged content")


def main(action, cache):
    if action == "fetch":
        cache.write_text(json.dumps(fetch()), encoding="utf-8")
    elif action == "render":
        print("Changed README files:", prepare(decode(cache.read_bytes())))
    elif action == "verify":
        verify(decode(cache.read_bytes()), fetch())
    else:
        raise ValueError("unknown step")


if __name__ == "__main__":
    try:
        main(sys.argv[1], Path(sys.argv[2]))
    except (OSError, ValueError, HTTPException, subprocess.CalledProcessError, RecursionError):
        sys.exit("Statistics check stopped. Check this step and the published snapshot.")
