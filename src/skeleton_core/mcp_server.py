"""
Model Context Protocol (MCP) JSON-RPC 2.0 Server for BoneCore-SDD (EARS Requirement W-01).
Configured in `.kiro/mcp.json` as `bonecore-skeleton-mcp`.

Supports:
  - Line-delimited JSON-RPC 2.0 over stdio (for Kiro IDE / MCP clients)
  - `--self-test` verification mode: `python3 -m src.skeleton_core.mcp_server --self-test`
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from src.skeleton_core.engine import BoneCoreEngine

TOOLS_MANIFEST = [
    {
        "name": "swap_domain_pack",
        "description": "Hot-swap the active EARS specification pack in < 5ms from .kiro/specs/domains/.",
        "inputSchema": {
            "type": "object",
            "properties": {"domain_id": {"type": "string"}},
            "required": ["domain_id"],
        },
    },
    {
        "name": "evaluate_payload",
        "description": "Evaluate a domain payload through System-1 Guard, System-2 Kiro Crew, and WAL Audit Store.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domain_id": {"type": "string"},
                "operation": {"type": "string"},
                "payload": {"type": "object"},
            },
            "required": ["domain_id", "operation", "payload"],
        },
    },
    {
        "name": "verify_invariants",
        "description": "Inspect compiled EARS clauses and System-1 invariants for a domain spec pack.",
        "inputSchema": {
            "type": "object",
            "properties": {"domain_id": {"type": "string"}},
            "required": ["domain_id"],
        },
    },
    {
        "name": "audit_chain_status",
        "description": "Verify SHA-256 hash-chain integrity and fetch recent SQLite WAL audit entries.",
        "inputSchema": {
            "type": "object",
            "properties": {"limit": {"type": "integer", "default": 10}},
        },
    },
]


class BoneCoreMCPServer:
    """JSON-RPC 2.0 MCP tool router backed by BoneCoreEngine."""

    def __init__(self, engine: BoneCoreEngine | None = None) -> None:
        self.engine = engine or BoneCoreEngine()

    def handle_jsonrpc(self, request: dict[str, Any]) -> dict[str, Any]:
        req_id = request.get("id")
        method = request.get("method", "")
        params = request.get("params") or {}

        try:
            if method == "initialize":
                result = {
                    "protocolVersion": "2024-11-05",
                    "serverInfo": {"name": "bonecore-skeleton-mcp", "version": "1.0.0"},
                    "capabilities": {"tools": {}},
                }
            elif method == "tools/list":
                result = {"tools": TOOLS_MANIFEST}
            elif method == "tools/call":
                tool_name = params.get("name")
                args = params.get("arguments") or {}
                payload_out = self._dispatch_tool(tool_name, args)
                result = {
                    "content": [{"type": "text", "text": json.dumps(payload_out, indent=2)}],
                    "structuredContent": payload_out,
                }
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                }
            return {"jsonrpc": "2.0", "id": req_id, "result": result}
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32000, "message": str(exc)},
            }

    def _dispatch_tool(self, name: str, args: dict[str, Any]) -> dict[str, Any]:
        if name == "swap_domain_pack":
            pack = self.engine.hot_swap_domain(str(args["domain_id"]))
            return {
                "swapped_to": pack.domain_id,
                "app_name": pack.app_name,
                "hotswap_ms": round(self.engine.last_hotswap_ms, 3),
                "clause_count": len(pack.clauses),
            }
        if name == "evaluate_payload":
            return self.engine.execute(
                domain_id=str(args["domain_id"]),
                operation=str(args["operation"]),
                payload=dict(args["payload"]),
            )
        if name == "verify_invariants":
            domain_id = str(args["domain_id"])
            pack = self.engine.spec_packs.get(domain_id)
            if pack is None:
                raise KeyError(f"Domain '{domain_id}' not found.")
            return pack.to_dict()
        if name == "audit_chain_status":
            limit = int(args.get("limit", 10))
            valid, length = self.engine.audit_store.verify_chain_integrity()
            return {
                "chain_valid": valid,
                "chain_length": length,
                "recent_events": self.engine.audit_store.list_recent_events(limit=limit),
            }
        raise ValueError(f"Unknown MCP tool: {name}")


def run_self_test() -> int:
    """Execute deterministic end-to-end JSON-RPC 2.0 MCP tool verification."""
    server = BoneCoreMCPServer()
    available_domains = list(server.engine.spec_packs.keys())
    if len(available_domains) < 2:
        print(f"[MCP Self-Test FAIL] Expected >=2 compiled domains, got {available_domains}", file=sys.stderr)
        return 1

    calls = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "swap_domain_pack", "arguments": {"domain_id": available_domains[0]}},
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "verify_invariants", "arguments": {"domain_id": available_domains[1]}},
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "evaluate_payload",
                "arguments": {
                    "domain_id": available_domains[0],
                    "operation": "mcp_probe",
                    "payload": {"limit_value": 100, "idempotency_key": "mcp-self-test-1"},
                },
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 6,
            "method": "tools/call",
            "params": {"name": "audit_chain_status", "arguments": {"limit": 5}},
        },
    ]

    for req in calls:
        resp = server.handle_jsonrpc(req)
        if "error" in resp:
            print(f"[MCP Self-Test FAIL] Request {req['id']}: {resp['error']}", file=sys.stderr)
            return 1

    print(
        f"[MCP Self-Test PASS] Verified {len(TOOLS_MANIFEST)} MCP tools across domains {available_domains}."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="BoneCore-SDD MCP JSON-RPC 2.0 Server")
    parser.add_argument("--self-test", action="store_true", help="Run automated JSON-RPC self-test")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    server = BoneCoreMCPServer()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            resp = server.handle_jsonrpc(req)
        except json.JSONDecodeError as exc:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
