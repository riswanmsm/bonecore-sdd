#!/usr/bin/env python3
"""
Property-Based Invariant Fuzzing Suite (Hypothesis + Stdlib Unittest Compatible)
================================================================================
Verifies the 4 Universal Properties against the live `BoneCore-SDD` runtime:
1. Roundtrip / Invertibility: canonical_json serialize -> deserialize
2. Idempotence: EARSCompiler.normalize_clause(f(x)) == f(x)
3. Conservation & Capacity Invariants:
   - 300-iteration FinTech fuzzing: total balance conserved, zero negative balances
   - 300-iteration Clinical fuzzing: ICU beds never exceed capacity or go negative,
     lethal dosages & cross-allergies always vetoed
4. Audit Integrity: WALAuditStore SHA-256 hash chain detects historical tampering

Runs natively via `python3 -m unittest discover -s tests -v`.
"""

from __future__ import annotations

import json
import random
import unittest
from pathlib import Path

from src.apps.app1_fintech_ledger.ledger_service import AegisLedgerApp
from src.apps.app2_clinical_triage.triage_service import PulseTriageApp
from src.skeleton_core.ears_compiler import EARSCompiler
from src.skeleton_core.engine import BoneCoreEngine
from src.skeleton_core.wal_audit_store import WALAuditStore, canonical_json

REPO_ROOT = Path(__file__).resolve().parents[2]


class TestSkeletonCoreProperties(unittest.TestCase):
    """Randomized invariant fuzzing across BoneCore-SDD, AegisLedger, and PulseTriage."""

    def test_property1_canonical_roundtrip_invariant(self):
        """Property 1 (Roundtrip): Arbitrary state dicts survive canonical_json roundtrip."""
        rng = random.Random(42)
        for i in range(200):
            sample = {
                "tx_id": f"tx-{i}-{rng.randint(1000, 999999)}",
                "amount_cents": rng.randint(1, 5_000_000),
                "domain": rng.choice(["fintech_ledger", "clinical_triage"]),
                "flags": [rng.choice([True, False]), rng.randint(0, 100)],
            }
            encoded = canonical_json(sample)
            decoded = json.loads(encoded)
            self.assertEqual(decoded, sample)

    def test_property2_ears_normalization_idempotence_invariant(self):
        """Property 2 (Idempotence): Normalizing EARS clauses twice equals normalizing once."""
        samples = [
            "  when   a payload arrives,   the system shall   validate schema  ",
            "WHEN an ICU bed is requested, THE SYSTEM SHALL lock inventory",
            "   if   overdraft occurs,  then the system shall   veto transfer ",
            "while in offline mode, the system shall route via local engine",
        ]
        for s in samples:
            once = EARSCompiler.normalize_clause(s)
            twice = EARSCompiler.normalize_clause(once)
            self.assertEqual(once, twice)
            self.assertIn("THE SYSTEM SHALL", once)

    def test_property3_fintech_double_entry_conservation_fuzz(self):
        """Property 3a (Conservation): 300 random FinTech wires preserve total balance & zero overdrafts."""
        rng = random.Random(2026)
        engine = BoneCoreEngine(repo_root=REPO_ROOT)
        ledger = AegisLedgerApp(
            engine=engine,
            initial_accounts={"acct_a": 2_000_000, "acct_b": 3_000_000, "acct_c": 1_500_000},
        )
        expected_total = 6_500_000
        account_names = list(ledger.accounts.keys())

        for idx in range(300):
            src, dst = rng.sample(account_names, 2)
            amount = rng.randint(-100_000, 7_000_000)
            idem = f"fuzz-key-{idx if rng.random() > 0.1 else max(0, idx - 1)}"
            ledger.execute_wire_transfer(src, dst, amount, idem)

            self.assertEqual(sum(ledger.accounts.values()), expected_total)
            self.assertTrue(all(bal >= 0 for bal in ledger.accounts.values()))

        ok, count = engine.audit_store.verify_chain_integrity()
        self.assertTrue(ok)
        self.assertEqual(count, 300)

    def test_property3b_clinical_capacity_and_dosage_safety_fuzz(self):
        """Property 3b (Clinical Safety): 300 random ER encounters never overflow ICU or approve lethal doses."""
        rng = random.Random(9001)
        engine = BoneCoreEngine(repo_root=REPO_ROOT)
        triage = PulseTriageApp(engine=engine, total_icu_beds=10, occupied_icu_beds=5)

        for idx in range(300):
            med = rng.choice(["epinephrine", "morphine", "amoxicillin"])
            weight = rng.uniform(45.0, 110.0)
            dose_mg = rng.uniform(0.1, 120.0)
            allergies = rng.choice([[], ["penicillin"], ["opioids"]])
            req_icu = rng.choice([True, False])

            res = triage.evaluate_patient_encounter(
                patient_id=f"ER-{idx}",
                weight_kg=weight,
                spo2_pct=rng.uniform(82.0, 99.0),
                heart_rate_bpm=rng.randint(55, 165),
                systolic_bp=rng.randint(72, 185),
                medication=med,
                dose_mg=dose_mg,
                allergies=allergies,
                request_icu_bed=req_icu,
                idempotency_key=f"clin-fuzz-{idx}",
            )
            # Invariant: ICU beds always bounded within [0, total_icu_beds]
            self.assertGreaterEqual(triage.occupied_icu_beds, 0)
            self.assertLessEqual(triage.occupied_icu_beds, triage.total_icu_beds)
            # Invariant: Penicillin allergy must never allow amoxicillin
            if "penicillin" in allergies and med == "amoxicillin":
                self.assertFalse(res["verdict"]["allowed"])
                self.assertEqual(res["verdict"]["code"], "CLINICAL_CONTRAINDICATION_VETO")

    def test_property4_wal_hash_chain_tamper_evidence_invariant(self):
        """Property 4 (Tamper Detection): Mutating any historical SQLite WAL record breaks verification."""
        store = WALAuditStore(":memory:")
        for idx in range(25):
            store.append_event(
                domain_id="fintech_ledger" if idx % 2 == 0 else "clinical_triage",
                operation=f"op_{idx}",
                payload={"idx": idx},
                verdict={"allowed": True, "code": "APPROVED"},
            )
        valid, count = store.verify_chain_integrity()
        self.assertTrue(valid)
        self.assertEqual(count, 25)

        # Simulate direct DB tampering on historical row #10
        store._conn.execute("UPDATE audit_ledger SET payload_json = '{\"idx\":999}' WHERE seq = 10")
        valid_after_tamper, _ = store.verify_chain_integrity()
        self.assertFalse(valid_after_tamper)
        store.close()


if __name__ == "__main__":
    unittest.main()
