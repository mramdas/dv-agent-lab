#!/usr/bin/env python3
"""Block edits under rtl/ and golden/.

Reads a hook payload on stdin. Exit 2 blocks the edit.
"""

from __future__ import annotations

import json
import sys


def paths_in(value) -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            if key in ("file_path", "path", "filePath"):
                if isinstance(item, str):
                    found.append(item)
            else:
                found.extend(paths_in(item))
    elif isinstance(value, list):
        for item in value:
            found.extend(paths_in(item))
    return found


def protected(path: str) -> bool:
    norm = path.replace("\\", "/").lower()
    parts = [p for p in norm.split("/") if p]
    return "rtl" in parts or "golden" in parts


def main() -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        payload = {}
    for path in paths_in(payload):
        if protected(path):
            print(f"Blocked: {path} is read-only", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
