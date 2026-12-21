#!/usr/bin/env python3
"""Read-only MCP server (stdio, JSON-RPC 2.0, newline-delimited) for Lean4HK_Law.

Exposes the pinned HK education-law corpus, findings and statute status
without any write access. Python stdlib only.

Tools:
  search_sections(query, cap?, lang?)   full-text search over extracted sections
  get_section(cap, section, lang?)      one section record with refs and notes
  list_findings(class?, cap?)           review candidates from data/findings
  statute_status(cap)                   official status/title/version from cached index
  list_scope()                          phase-1 scope and roles

Run:  python scripts/mcp_server.py
Wire into an MCP client as: command=python, args=[<abs>/scripts/mcp_server.py]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import EXTRACTED, FINDINGS, INDEX_DIR, LANG_CODES, current_version, load_scope, read_json  # noqa: E402

SERVER_INFO = {"name": "lean4hk-law", "version": "0.1.0"}
PROTOCOL = "2024-11-05"

TOOLS = [
    {
        "name": "search_sections",
        "description": "Search extracted HKeL sections (zh-Hant or en) of the phase-1 HK education-law scope. Read-only; returns matching sections with quotes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "text to search (case-insensitive)"},
                "cap": {"type": "string", "description": "optional Cap number, e.g. 279 or 279A"},
                "lang": {"type": "string", "enum": ["zh-Hant", "en"], "default": "zh-Hant"},
                "limit": {"type": "integer", "default": 10},
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_section",
        "description": "Return one extracted section record (heading, status, text, references, notes).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "cap": {"type": "string"},
                "section": {"type": "string", "description": "e.g. s40AL, s88"},
                "lang": {"type": "string", "enum": ["zh-Hant", "en"], "default": "zh-Hant"},
            },
            "required": ["cap", "section"],
        },
    },
    {
        "name": "list_findings",
        "description": "List review candidates from data/findings/findings.json (optional filters by class or cap). These are candidates, not legal conclusions.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "class": {"type": "string", "description": "e.g. HK-D4"},
                "cap": {"type": "string"},
                "limit": {"type": "integer", "default": 50},
            },
        },
    },
    {
        "name": "statute_status",
        "description": "Official status / title / current version date of a Cap from the cached HKeL index.",
        "inputSchema": {
            "type": "object",
            "properties": {"cap": {"type": "string"}},
            "required": ["cap"],
        },
    },
    {
        "name": "list_scope",
        "description": "Phase-1 scope (caps and roles) of Lean4HK_Law.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _scope_caps() -> list[str]:
    return load_scope().get("phase1", [])


def _cap(value) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+[A-Z]*", value):
        raise ValueError("cap must contain digits followed by optional uppercase letters")
    return value


def _lang(value) -> str:
    lang = value or "zh-Hant"
    if lang not in LANG_CODES:
        raise ValueError(f"lang must be one of: {', '.join(LANG_CODES)}")
    return lang


def _limit(args: dict, default: int, maximum: int) -> int:
    raw = args.get("limit", default)
    if raw is None:
        raw = default
    if isinstance(raw, bool) or not isinstance(raw, int):
        raise ValueError("limit must be an integer")
    if not 1 <= raw <= maximum:
        raise ValueError(f"limit must be between 1 and {maximum}")
    return raw


def tool_search_sections(args: dict) -> str:
    q = (args.get("query") or "").lower()
    cap = _cap(args["cap"]) if args.get("cap") is not None else None
    lang = _lang(args.get("lang"))
    limit = _limit(args, default=10, maximum=100)
    caps = [cap] if cap else _scope_caps()
    hits = []
    for c in caps:
        p = EXTRACTED / f"cap_{c}_{lang}.json"
        if not p.exists():
            raise ValueError(f"no extracted JSON for Cap {c} [{lang}]")
        d = read_json(p)
        for s in d["sections"]:
            hay = (s.get("heading") or "") + " " + (s.get("text") or "")
            if q in hay.lower():
                idx = hay.lower().find(q)
                start = max(0, idx - 80)
                hits.append({"cap": c, "section": s["name"], "num": s["num"], "heading": s.get("heading"),
                             "status": s.get("reason"), "excerpt": hay[start:start + 260]})
                if len(hits) >= limit:
                    break
        if len(hits) >= limit:
            break
    return json.dumps({"query": q, "lang": lang, "count": len(hits), "hits": hits}, ensure_ascii=False)


def tool_get_section(args: dict) -> str:
    cap = _cap(args.get("cap"))
    sec = args.get("section", "")
    lang = _lang(args.get("lang"))
    p = EXTRACTED / f"cap_{cap}_{lang}.json"
    if not p.exists():
        raise ValueError(f"no extracted JSON for Cap {cap} [{lang}]")
    d = read_json(p)
    for s in d["sections"]:
        if s["name"] == sec or s["num"] == sec:
            out = {k: s.get(k) for k in ("name", "num", "heading", "reason", "status", "startPeriod", "part",
                                         "part_heading", "subsections", "text", "notes")}
            out["refs"] = [{k: r.get(k) for k in ("text", "kind", "target_section", "target_cap", "target_subref",
                                                   "target_schedule", "href", "cross_context", "in_source_note")}
                           for r in s.get("refs", [])]
            out["cap"] = cap
            out["lang"] = lang
            return json.dumps(out, ensure_ascii=False)
    raise ValueError(f"section {sec} not found in Cap {cap} [{lang}]")


def tool_list_findings(args: dict) -> str:
    data = read_json(FINDINGS / "findings.json", {}) or {}
    items = data.get("findings", [])
    if args.get("class"):
        items = [f for f in items if f["class"] == args["class"]]
    cap = _cap(args["cap"]) if args.get("cap") is not None else None
    if cap:
        items = [f for f in items if f["cap"] == cap]
    limit = _limit(args, default=50, maximum=500)
    out = {"epistemic_status": data.get("epistemic_status"), "total": len(items), "items": items[:limit]}
    return json.dumps(out, ensure_ascii=False)


def tool_statute_status(args: dict) -> str:
    cap = _cap(args.get("cap"))
    out = {"cap": cap}
    for lang, fn in (("en", "hkel_list_c_all_en.json"), ("zh-Hant", "hkel_list_c_all_zh-Hant.json")):
        data = read_json(INDEX_DIR / fn, {}) or {}
        for ch in data.get("Chapter", []):
            if ch and str(ch.get("CapNo")) == cap:
                v = current_version(ch)
                vd = v.get("VersionDate") or {}
                out[lang] = {
                    "title": ch.get("ChapterTitleEnglish") or ch.get("ChapterTitleTraditionalChinese"),
                    "legislation_type": ch.get("LegislationType"),
                    "status": vd.get("statusCategory"),
                    "version_date": (vd.get("value") or "")[:10],
                    "web": v.get("Web"),
                }
                break
    if "en" not in out:
        raise ValueError("cap not found in cached index")
    return json.dumps(out, ensure_ascii=False)


def tool_list_scope(args: dict) -> str:
    return json.dumps(load_scope(), ensure_ascii=False)


HANDLERS = {
    "search_sections": tool_search_sections,
    "get_section": tool_get_section,
    "list_findings": tool_list_findings,
    "statute_status": tool_statute_status,
    "list_scope": tool_list_scope,
}


def handle(msg: object) -> dict | None:
    if not isinstance(msg, dict):
        return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "request must be an object"}}
    mid = msg.get("id")
    method = msg.get("method")
    if not isinstance(method, str):
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32600, "message": "method must be a string"}}
    params = msg.get("params", {})
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": "params must be an object"}}
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": mid, "result": {
            "protocolVersion": PROTOCOL, "capabilities": {"tools": {}}, "serverInfo": SERVER_INFO}}
    if method in ("notifications/initialized", "notifications/cancelled"):
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": mid, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        if not isinstance(name, str):
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": "name must be a string"}}
        args = params.get("arguments", {})
        if args is None:
            args = {}
        if not isinstance(args, dict):
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": "arguments must be an object"}}
        fn = HANDLERS.get(name)
        if not fn:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"unknown tool {name}"}}
        try:
            text = fn(args)
            return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": text}], "isError": False}}
        except Exception as e:  # noqa: BLE001
            return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": f"error: {e}"}], "isError": True}}
    if mid is None:
        return None
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"method not found: {method}"}}


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}) + "\n")
            sys.stdout.flush()
            continue
        try:
            resp = handle(msg)
        except Exception as exc:  # keep the stdio server alive on one bad request
            resp = {"jsonrpc": "2.0", "id": msg.get("id") if isinstance(msg, dict) else None,
                    "error": {"code": -32603, "message": f"internal error: {exc}"}}
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
