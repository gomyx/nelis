#!/usr/bin/env python3
"""nelis: Reports DROP TABLE, INDEX, VIEW, SEQUENCE and SCHEMA statements in SQL migrations that lack IF EXISTS.

Usage: python3 main.py [--json] [--quiet] [--max N] FILE [FILE ...]
Exit status: 0 nothing found, 1 findings, 2 a file could not be read.
MIT License. See LICENSE.
"""
import argparse
import json
import os
import sys

import re

STMT = re.compile(r"\bDROP\s+(TABLE|INDEX|VIEW|SEQUENCE|SCHEMA)\s+(?!IF\s+EXISTS\b)", re.I)


def check(text, base="."):
    """Return (line, message) for DROP statements without IF EXISTS."""
    out = []
    for n, raw in enumerate(text.splitlines(), 1):
        code = raw.split("--", 1)[0]
        for m in STMT.finditer(code):
            out.append((n, f"DROP {m.group(1).upper()} without IF EXISTS"))
    return out



def main(argv=None):
    ap = argparse.ArgumentParser(prog="nelis", description="Reports DROP TABLE, INDEX, VIEW, SEQUENCE and SCHEMA statements in SQL migrations that lack IF EXISTS.")
    ap.add_argument("files", nargs="+", help="files to check ('-' reads standard input)")
    ap.add_argument("--json", action="store_true", help="print one JSON object per finding")
    ap.add_argument("--quiet", action="store_true", help="print nothing; only set the exit status")
    ap.add_argument("--max", type=int, default=0, metavar="N", help="stop after N findings (0 = no limit)")
    args = ap.parse_args(argv)
    total = 0
    for path in args.files:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"nelis: {path}: {e}", file=sys.stderr)
            return 2
        base = "." if path == "-" else os.path.dirname(path) or "."
        for line, message in sorted(check(text, base)):
            total += 1
            if not args.quiet:
                if args.json:
                    print(json.dumps({"file": path, "line": line, "message": message}))
                else:
                    print(f"{path}:{line}: {message}")
            if args.max and total >= args.max:
                return 1
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
