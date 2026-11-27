"""
Application 2: PulseTriage — Clinical ER Acuity & Medication Safety Verifier.
Powered by the exact same `BoneCoreEngine` class compiled from `.kiro/specs/domains/clinical_triage.md`.
"""

from __future__ import annotations

from typing import Any

from src.skeleton_core.ears_compiler import DomainSpecPack
from src.skeleton_core.engine import BoneCoreEngine
from src.skeleton_core.system1_guard import GuardVerdict


MAX_SAFE_MG_PER_KG: dict[str, float] = {
    "epinephrine": 0.05,
    "morphine": 0.20,
    "amoxicillin": 50.0,
    "heparin": 100.0,
    "acetaminophen": 15.0,
}

ALLERGY_CROSS_REACTIONS: dict[str, set[str]] = {
    "penicillin": {"amoxicillin", "ampicillin", "piperacillin"},
    "opioids": {"morphine", "fentanyl", "hydromorphone"},
    "heparin": {"heparin", "enoxaparin"},
}


class PulseTriageApp:
    """Clinical ER triage & medication guardrail app running on BoneCoreEngine."""

    DOMAIN_ID = "clinical_triage"

    def __init__(
        self,
        engine: BoneCoreEngine | None = None,
        total_icu_beds: int = 12,
        occupied_icu_beds: int = 9,
    ) -> None:
        self.engine = engine or BoneCoreEngine()
        self.total_icu_beds = total_icu_beds
        self.occupied_icu_beds = occupied_icu_beds
        self.admitted_encounters: list[dict[str, Any]] = []
        self.vetoed_orders: int = 0

        self.engine.register_domain_handler(
            domain_id=self.DOMAIN_ID,
            invariant_fn=self._check_clinical_invariants,
            apply_fn=self._apply_patient_encounter,
            state_fn=self.get_state,
        )

    @staticmethod
    def compute_esi_level(spo2_pct: float, heart_rate_bpm: int, systolic_bp: int) -> tuple[int, str]:
        """Deterministic Emergency Severity Index (ESI 1-5) scoring (CLIN-E01)."""
        if spo2_pct < 90 or systolic_bp < 80 or heart_rate_bpm > 150 or heart_rate_bpm < 40:
            return 1, "ESI-1 (Immediate Resuscitation)"
        if spo2_pct < 94 or heart_rate_bpm > 120 or systolic_bp > 180:
            return 2, "ESI-2 (Emergent)"
        if heart_rate_bpm > 100 or systolic_bp < 95:
            return 3, "ESI-3 (Urgent)"
        if spo2_pct < 97:
            return 4, "ESI-4 (Less Urgent)"
        return 5, "ESI-5 (Non-Urgent)"

    def _check_clinical_invariants(
        self,
        spec: DomainSpecPack,
        payload: dict[str, Any],
    ) -> GuardVerdict | None:
        weight_kg = payload.get("weight_kg")
        spo2_pct = payload.get("spo2_pct")
        heart_rate_bpm = payload.get("heart_rate_bpm")
        systolic_bp = payload.get("systolic_bp")
        medication = str(payload.get("medication", "")).strip().lower()
        dose_mg = payload.get("dose_mg", 0.0)
        allergies = [str(a).strip().lower() for a in payload.get("allergies", [])]
        request_icu_bed = bool(payload.get("request_icu_bed", False))

        if (
            not isinstance(weight_kg, (int, float))
            or weight_kg <= 0
            or not isinstance(spo2_pct, (int, float))
            or not (0 < spo2_pct <= 100)
            or not isinstance(heart_rate_bpm, int)
            or heart_rate_bpm <= 0
            or not isinstance(systolic_bp, int)
            or systolic_bp <= 0
        ):
            self.vetoed_orders += 1
            return GuardVerdict(
                allowed=False,
                code="INVALID_CLINICAL_VITALS_VETO",
                reason="Invalid physiological vitals or patient weight.",
                latency_ms=0.0,
                violated_clause_id="CLIN-E01",
                state_snapshot=self.get_state(),
            )

        # Check drug allergy contraindications (CLIN-IF01)
        for allergy in allergies:
            blocked_drugs = ALLERGY_CROSS_REACTIONS.get(allergy, {allergy})
            if medication in blocked_drugs:
                self.vetoed_orders += 1
                return GuardVerdict(
                    allowed=False,
                    code="CLINICAL_CONTRAINDICATION_VETO",
                    reason=(
                        f"Medication '{medication}' is contraindicated for documented allergy "
                        f"'{allergy}' (anaphylaxis/toxicity risk)."
                    ),
                    latency_ms=0.0,
                    violated_clause_id="CLIN-IF01",
                    state_snapshot=self.get_state(),
                )

        # Check weight-normalized dosage ceiling (CLIN-IF01)
        if medication and isinstance(dose_mg, (int, float)) and dose_mg > 0:
            dose_mg_per_kg = float(dose_mg) / float(weight_kg)
            max_safe = MAX_SAFE_MG_PER_KG.get(medication)
            if max_safe is not None and dose_mg_per_kg > max_safe:
                self.vetoed_orders += 1
                return GuardVerdict(
                    allowed=False,
                    code="LETHAL_DOSAGE_VETO",
                    reason=(
                        f"Ordered {medication} {dose_mg_per_kg:.3f} mg/kg exceeds safe ceiling "
                        f"{max_safe:.3f} mg/kg."
                    ),
                    latency_ms=0.0,
                    violated_clause_id="CLIN-IF01",
                    state_snapshot=self.get_state(),
                )

        # Atomic ICU bed capacity lock (CLIN-E02)
        if request_icu_bed and self.occupied_icu_beds >= self.total_icu_beds:
            self.vetoed_orders += 1
            return GuardVerdict(
                allowed=False,
                code="ICU_CAPACITY_EXHAUSTED_VETO",
                reason=f"Zero ICU beds available ({self.occupied_icu_beds}/{self.total_icu_beds} occupied).",
                latency_ms=0.0,
                violated_clause_id="CLIN-E02",
                state_snapshot=self.get_state(),
            )

        return None

    def _apply_patient_encounter(
        self,
        spec: DomainSpecPack,
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        esi_num, esi_label = self.compute_esi_level(
            float(payload["spo2_pct"]),
            int(payload["heart_rate_bpm"]),
            int(payload["systolic_bp"]),
        )
        request_icu = bool(payload.get("request_icu_bed", False))
        bed_assigned = False
        if request_icu:
            if self.occupied_icu_beds >= self.total_icu_beds:
                raise RuntimeError("ICU capacity overflow prevented!")
            self.occupied_icu_beds += 1
            bed_assigned = True

        medication = str(payload.get("medication", "")).strip().lower()
        dose_mg = float(payload.get("dose_mg", 0.0))
        weight_kg = float(payload["weight_kg"])

        encounter = {
            "patient_id": str(payload.get("patient_id", "ER-ANON")),
            "esi_level": esi_num,
            "esi_label": esi_label,
            "medication": medication,
            "dose_mg": dose_mg,
            "dose_mg_per_kg": round(dose_mg / weight_kg, 4) if dose_mg > 0 else 0.0,
            "icu_bed_assigned": bed_assigned,
            "available_icu_beds": self.total_icu_beds - self.occupied_icu_beds,
        }
        self.admitted_encounters.append(encounter)
        return encounter

    def evaluate_patient_encounter(
        self,
        patient_id: str,
        weight_kg: float,
        spo2_pct: float,
        heart_rate_bpm: int,
        systolic_bp: int,
        medication: str,
        dose_mg: float,
        allergies: list[str] | None = None,
        request_icu_bed: bool = False,
        idempotency_key: str | None = None,
    ) -> dict[str, Any]:
        """Submit clinical ER encounter & medication order through BoneCoreEngine."""
        payload: dict[str, Any] = {
            "patient_id": patient_id,
            "weight_kg": weight_kg,
            "spo2_pct": spo2_pct,
            "heart_rate_bpm": heart_rate_bpm,
            "systolic_bp": systolic_bp,
            "medication": medication,
            "dose_mg": dose_mg,
            "allergies": allergies or [],
            "request_icu_bed": request_icu_bed,
        }
        if idempotency_key:
            payload["idempotency_key"] = idempotency_key
        out = self.engine.execute(self.DOMAIN_ID, "clinical_triage", payload)
        if not out["verdict"]["allowed"] and out["verdict"]["code"] == "IDEMPOTENCY_REPLAY_VETO":
            self.vetoed_orders += 1
        return out

    def get_state(self) -> dict[str, Any]:
        available = self.total_icu_beds - self.occupied_icu_beds
        return {
            "domain_id": self.DOMAIN_ID,
            "total_icu_beds": self.total_icu_beds,
            "occupied_icu_beds": self.occupied_icu_beds,
            "available_icu_beds": available,
            "capacity_invariant_intact": 0 <= self.occupied_icu_beds <= self.total_icu_beds,
            "admitted_count": len(self.admitted_encounters),
            "vetoed_count": self.vetoed_orders,
            "recent_encounters": self.admitted_encounters[-10:],
        }

    def run_demo_scenarios(self) -> list[dict[str, Any]]:
        """Execute representative approved & vetoed Clinical ER scenarios."""
        return [
            self.evaluate_patient_encounter(
                "ER-104", 70.0, 86.0, 138, 84, "epinephrine", 1.0, [], True, "clin-demo-001"
            ),
            self.evaluate_patient_encounter(
                "ER-105", 65.0, 91.0, 118, 105, "morphine", 40.0, [], False, "clin-demo-002"
            ),
            self.evaluate_patient_encounter(
                "ER-106", 75.0, 95.0, 102, 118, "amoxicillin", 500.0, ["penicillin"], False, "clin-demo-003"
            ),
        ]
