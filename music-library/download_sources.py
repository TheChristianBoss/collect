#!/usr/bin/env python3
"""Clone selected upstream repositories locally; no score rights are granted."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))["sources"]
BY_ID = {s["id"]: s for s in SOURCES}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--list", action="store_true")
    p.add_argument("--source", action="append", choices=sorted(BY_ID))
    p.add_argument("--all", action="store_true", help="Select all upstream references except reference-only sources.")
    p.add_argument("--acknowledge-rights", action="store_true", help="Confirm you reviewed applicable upstream terms before cloning selected non-candidate sources.")
    args = p.parse_args()
    if args.list:
        for s in SOURCES:
            print(f'{s["id"]:24} {s["status"]:16} {s["rights"]}')
        return 0
    if not shutil.which("git"):
        p.error("Install Git first.")
    ids = list(BY_ID) if args.all else (args.source or ["openscore-lieder"])
    targets = ROOT / "upstream"
    targets.mkdir(exist_ok=True)
    failures = 0
    lock = {}
    for name in dict.fromkeys(ids):
        s = BY_ID[name]
        if s["status"] == "reference-only":
            print(f'SKIP {name}: reference only; see {s["url"]}')
            continue
        if s["status"] != "candidate" and not args.acknowledge_rights:
            print(f'SKIP {name}: review {s["rights"]}')
            continue
        dest = targets / name
        try:
            if not dest.exists():
                subprocess.run(["git", "clone", "--depth", "1", s["url"] + ".git", str(dest)], check=True)
            actual = subprocess.check_output(["git", "-C", str(dest), "remote", "get-url", "origin"], text=True).strip()
            if actual.rstrip("/") not in (s["url"], s["url"] + ".git"):
                raise RuntimeError("Unexpected origin; refusing to index this directory.")
            sha = subprocess.check_output(["git", "-C", str(dest), "rev-parse", "HEAD"], text=True).strip()
            lock[name] = {"url": s["url"], "commit": sha}
            print(f"OK {name} {sha}")
        except (subprocess.CalledProcessError, OSError, RuntimeError) as e:
            failures += 1
            print(f"FAILED {name}: {e}")
    lock_path = targets / "revisions.json"
    previous = json.loads(lock_path.read_text(encoding="utf-8")) if lock_path.exists() else {}
    previous.update(lock)
    lock_path.write_text(json.dumps(previous, indent=2) + "\n", encoding="utf-8")
    return int(failures > 0)

if __name__ == "__main__":
    raise SystemExit(main())
