#!/usr/bin/env python3
"""
Dual-App Integration & Architectural Decoupling Suite (`BoneCore-SDD`)
======================================================================
Proves the Skeleton Crew mandate:
1. One untouched `BoneCoreEngine` instance powers BOTH `AegisLedgerApp` and `PulseTriageApp`.
2. Hot-swapping `.kiro/specs/domains/*.md` executes in < 15ms.
3. Zero imports from `src.apps` exist anywhere inside `src/skeleton_core/`.
4. MCP JSON-RPC 2.0 server and Split-Screen Web Portal endpoints operate cleanly end-to-end.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from create_domain_pack import generate_domain_spec_markdown  # noqa: E402
from src.apps.app1_fintech_ledger.ledger_service import AegisLedgerApp
from src.apps.app2_clinical_triage.triage_service import PulseTriageApp
from src.skeleton_core.ears_compiler import EARSCompiler
from src.skeleton_core.engine import BoneCoreEngine
from src.skeleton_core.mcp_server import BoneCoreMCPServer
from src.web.server import BoneCorePortal, DASHBOARD_HTML

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestDualAppsAndSkeletonCore(unittest.TestCase):
    """End-to-end verification of the BoneCore Skeleton Crew architecture."""

    def test_zero_domain_leakage_in_skeleton_core(self):
        skeleton_dir = REPO_ROOT / "src" / "skeleton_core"
        for py_file in skeleton_dir.rglob("*.py"):
            content = py_file.read_text(encoding="utf-8")
            self.assertIsNone(
                re.search(r"\b(from|import)\s+src\.apps\b", content),
                f"Decoupling violation in {py_file.name}",
            )
            self.assertNotIn("fintech_ledger", content)
            self.assertNotIn("clinical_triage", content)

    def test_shared_engine_hot_swaps_between_fintech_and_clinical(self):
        engine = BoneCoreEngine(repo_root=REPO_ROOT)
        fintech = AegisLedgerApp(engine=engine)
        clinical = PulseTriageApp(engine=engine)

        self.assertIn("fintech_ledger", engine.spec_packs)
        self.assertIn("clinical_triage", engine.spec_packs)

        # Hot-swap to FinTech and run demo scenarios
        fin_pack = engine.hot_swap_domain("fintech_ledger")
        self.assertEqual(fin_pack.domain_id, "fintech_ledger")
        self.assertLess(engine.last_hotswap_ms, 15.0)
        fin_results = fintech.run_demo_scenarios()
        self.assertTrue(fin_results[0]["verdict"]["allowed"])
        self.assertEqual(fin_results[1]["verdict"]["code"], "VELOCITY_LIMIT_EXCEEDED_VETO")
        self.assertEqual(fin_results[2]["verdict"]["code"], "IDEMPOTENCY_REPLAY_VETO")
        self.assertEqual(fin_results[3]["verdict"]["code"], "OVERDRAFT_CONSERVATION_VETO")

        # Hot-swap same engine instance to Clinical ER and run demo scenarios
        clin_pack = engine.hot_swap_domain("clinical_triage")
        self.assertEqual(clin_pack.domain_id, "clinical_triage")
        self.assertLess(engine.last_hotswap_ms, 15.0)
        clin_results = clinical.run_demo_scenarios()
        self.assertTrue(clin_results[0]["verdict"]["allowed"])
        self.assertEqual(clin_results[0]["result"]["esi_level"], 1)
        self.assertEqual(clin_results[1]["verdict"]["code"], "LETHAL_DOSAGE_VETO")
        self.assertEqual(clin_results[2]["verdict"]["code"], "CLINICAL_CONTRAINDICATION_VETO")

        # Verify unified WAL audit chain covers both domains intact
        valid, count = engine.audit_store.verify_chain_integrity()
        self.assertTrue(valid)
        self.assertEqual(count, 7)

    def test_mcp_jsonrpc_server_tools(self):
        engine = BoneCoreEngine(repo_root=REPO_ROOT)
        AegisLedgerApp(engine=engine)
        PulseTriageApp(engine=engine)
        mcp = BoneCoreMCPServer(engine=engine)

        list_resp = mcp.handle_jsonrpc({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}})
        tool_names = [t["name"] for t in list_resp["result"]["tools"]]
        self.assertEqual(
            tool_names,
            ["swap_domain_pack", "evaluate_payload", "verify_invariants", "audit_chain_status"],
        )

        eval_resp = mcp.handle_jsonrpc(
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {
                    "name": "evaluate_payload",
                    "arguments": {
                        "domain_id": "fintech_ledger",
                        "operation": "wire_transfer",
                        "payload": {
                            "sender": "treasury_vault",
                            "receiver": "merchant_alpha",
                            "amount_cents": 250_000,
                            "idempotency_key": "mcp-test-wire-1",
                        },
                    },
                },
            }
        )
        structured = eval_resp["result"]["structuredContent"]
        self.assertTrue(structured["verdict"]["allowed"])

    def test_web_portal_controller_dual_flows(self):
        portal = BoneCorePortal(repo_root=REPO_ROOT)
        swap_res = portal.handle_hotswap("clinical_triage")
        self.assertEqual(swap_res["swapped_to"], "clinical_triage")

        fin_res = portal.handle_fintech_transfer(
            {
                "sender": "treasury_vault",
                "receiver": "escrow_reserve",
                "amount_cents": 1_000_000,
                "idempotency_key": "portal-fin-1",
            }
        )
        self.assertTrue(fin_res["execution"]["verdict"]["allowed"])

        clin_res = portal.handle_clinical_triage(
            {
                "patient_id": "ER-PORTAL",
                "weight_kg": 70,
                "spo2_pct": 88,
                "heart_rate_bpm": 140,
                "systolic_bp": 84,
                "medication": "epinephrine",
                "dose_mg": 1.0,
                "allergies": [],
                "request_icu_bed": True,
            }
        )
        self.assertTrue(clin_res["execution"]["verdict"]["allowed"])
        self.assertEqual(clin_res["state"]["engine_status"]["audit_chain"]["valid"], True)

    def test_specter_guiding_ghost_ux_present_in_dashboard(self):
        self.assertIn("Spec-ter", DASHBOARD_HTML)
        self.assertIn("tap-next", DASHBOARD_HTML)
        self.assertIn("scareMe()", DASHBOARD_HTML)
        self.assertIn("Dr. Frankenstein", DASHBOARD_HTML)

    def test_open_source_domain_pack_generator_compiles(self):
        md = generate_domain_spec_markdown(
            domain_id="supply_chain",
            app_name="VaultChain Guard",
            resource_unit="PALLETS",
            max_single_tx_limit=500,
        )
        pack = EARSCompiler().compile_text(md, source_path="supply_chain.md")
        self.assertEqual(pack.domain_id, "supply_chain")
        self.assertEqual(pack.app_name, "VaultChain Guard")
        self.assertEqual(pack.max_single_tx_limit, 500)
        self.assertEqual(len(pack.clauses), 3)


if __name__ == "__main__":
    unittest.main()
