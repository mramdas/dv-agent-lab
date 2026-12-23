#!/usr/bin/env python3
"""Read-only MCP server for the lab regression database.

No third-party packages. Speaks MCP over stdio.
"""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "regress.db"


def reply(msg_id, result=None, error=None):
    body = {"jsonrpc": "2.0", "id": msg_id}
    if error is not None:
        body["error"] = error
    else:
        body["result"] = result
    sys.stdout.write(json.dumps(body) + "\n")
    sys.stdout.flush()


def list_failed(run_id: str) -> list[dict]:
    con = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
    try:
        rows = con.execute(
            "SELECT test, seed, status, log FROM results WHERE run=? AND status='FAIL' ORDER BY test",
            (run_id,),
        ).fetchall()
    finally:
        con.close()
    return [
        {"test": test, "seed": seed, "status": status, "log": log}
        for test, seed, status, log in rows
    ]


TOOLS = [
    {
        "name": "list_failed",
        "description": "List failed tests for a regression run. Read-only. Example run_id: nightly.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "run_id": {"type": "string", "description": "Regression run name, for example nightly."}
            },
            "required": ["run_id"],
        },
    }
]


def handle(msg: dict) -> None:
    method = msg.get("method")
    msg_id = msg.get("id")
    if method == "initialize":
        reply(msg_id, {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "regress-db", "version": "1.0.0"},
        })
        return
    if method == "notifications/initialized":
        return
    if method == "ping":
        reply(msg_id, {})
        return
    if method == "tools/list":
        reply(msg_id, {"tools": TOOLS})
        return
    if method == "tools/call":
        params = msg.get("params") or {}
        name = params.get("name")
        args = params.get("arguments") or {}
        if name != "list_failed":
            reply(msg_id, error={"code": -32602, "message": f"unknown tool {name}"})
            return
        run_id = str(args.get("run_id", ""))
        rows = list_failed(run_id)
        reply(msg_id, {"content": [{"type": "text", "text": json.dumps(rows, indent=2)}]})
        return
    if msg_id is not None:
        reply(msg_id, error={"code": -32601, "message": f"unknown method {method}"})


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        msg = json.loads(line)
        handle(msg)


if __name__ == "__main__":
    main()
