#!/usr/bin/env python3
"""Cluster logs by the first UVM_ERROR or UVM_FATAL."""

from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

PAT = re.compile(r"UVM_(ERROR|FATAL).*")


def main() -> int:
    logs_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "logs")
    groups: dict[str, list[str]] = collections.defaultdict(list)
    for log in sorted(logs_dir.glob("*.log")):
        for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
            match = PAT.search(line)
            if match:
                sig = re.sub(r"\d+", "N", match.group(0))
                groups[sig].append(log.name)
                break
    for sig, names in groups.items():
        print(f"{len(names)}  {sig}")
        for name in names:
            print(f"    {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
