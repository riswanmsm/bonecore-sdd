---
domain_id: clinical_triage
app_name: "PulseTriage: Clinical ER Acuity & Medication Safety Verifier"
version: "1.0.0"
resource_unit: "ICU_BEDS"
max_single_tx_limit: 1000
---

# Domain Spec Pack 2: PulseTriage (Clinical ER Triage & Safety)

## EARS Domain Clauses
* **CLIN-E01:** WHEN patient vitals are submitted (`spo2_pct`, `heart_rate_bpm`, `systolic_bp`), THE SYSTEM SHALL compute an Emergency Severity Index (`ESI` 1 to 5) within 5ms.
* **CLIN-E02:** WHEN an ICU bed allocation is requested for an ESI-1/ESI-2 patient, THE SYSTEM SHALL atomically decrement available ICU capacity without exceeding total ward beds.
* **CLIN-IF01:** IF a medication order exceeds `max_safe_mg_per_kg` or conflicts with documented patient allergies/contraindications, THEN THE SYSTEM SHALL veto the order with `CLINICAL_CONTRAINDICATION_VETO`.
