"""
Split-Screen Dual-App Chameleon Web Dashboard (`src/web/server.py`).
Demonstrates one shared `BoneCoreEngine` dynamically hot-swapping `.kiro/specs/domains/*.md`
to power both Application 1 (`AegisLedger` FinTech) and Application 2 (`PulseTriage` Clinical ER).

Usage:
  python3 -m src.web.server --port 8090
  python3 -m src.web.server --smoke-test
"""

from __future__ import annotations

import argparse
import json
import sys
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from src.apps.app1_fintech_ledger.ledger_service import AegisLedgerApp
from src.apps.app2_clinical_triage.triage_service import PulseTriageApp
from src.skeleton_core.engine import BoneCoreEngine


class BoneCorePortal:
    """Shared controller binding one BoneCoreEngine instance to both apps."""

    def __init__(self, repo_root: str | Path | None = None, db_path: str | Path = ":memory:") -> None:
        self.engine = BoneCoreEngine(repo_root=repo_root, db_path=db_path)
        self.fintech = AegisLedgerApp(engine=self.engine)
        self.clinical = PulseTriageApp(engine=self.engine)
        self.last_execution: dict[str, Any] | None = None

    def get_full_state(self) -> dict[str, Any]:
        status = self.engine.get_status()
        return {
            "project": "BoneCore-SDD",
            "track": "Skeleton Crew",
            "engine_status": status,
            "fintech_state": self.fintech.get_state(),
            "clinical_state": self.clinical.get_state(),
            "last_execution": self.last_execution,
        }

    def handle_hotswap(self, domain_id: str) -> dict[str, Any]:
        pack = self.engine.hot_swap_domain(domain_id)
        return {
            "swapped_to": pack.domain_id,
            "app_name": pack.app_name,
            "hotswap_ms": round(self.engine.last_hotswap_ms, 3),
            "clause_count": len(pack.clauses),
            "state": self.get_full_state(),
        }

    def handle_fintech_transfer(self, body: dict[str, Any]) -> dict[str, Any]:
        res = self.fintech.execute_wire_transfer(
            sender=str(body.get("sender", "treasury_vault")),
            receiver=str(body.get("receiver", "merchant_alpha")),
            amount_cents=int(body.get("amount_cents", 0)),
            idempotency_key=str(body.get("idempotency_key", "")),
            memo=str(body.get("memo", "web_wire")),
        )
        self.last_execution = res
        return {"execution": res, "state": self.get_full_state()}

    def handle_clinical_triage(self, body: dict[str, Any]) -> dict[str, Any]:
        res = self.clinical.evaluate_patient_encounter(
            patient_id=str(body.get("patient_id", "ER-WEB")),
            weight_kg=float(body.get("weight_kg", 70.0)),
            spo2_pct=float(body.get("spo2_pct", 96.0)),
            heart_rate_bpm=int(body.get("heart_rate_bpm", 88)),
            systolic_bp=int(body.get("systolic_bp", 120)),
            medication=str(body.get("medication", "acetaminophen")),
            dose_mg=float(body.get("dose_mg", 500.0)),
            allergies=list(body.get("allergies", [])),
            request_icu_bed=bool(body.get("request_icu_bed", False)),
            idempotency_key=body.get("idempotency_key"),
        )
        self.last_execution = res
        return {"execution": res, "state": self.get_full_state()}


DASHBOARD_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>BoneCore-SDD | Kiroween 2026 Skeleton Crew Cockpit</title>
<style>
  :root {
    --bg: #090b10;
    --panel: #111622;
    --panel-alt: #161d2d;
    --border: #263149;
    --text: #e6edf7;
    --muted: #93a4c3;
    --accent-orange: #ff7a18;
    --accent-purple: #9b6dff;
    --green: #10b981;
    --red: #ef4444;
    --cyan: #22d3ee;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: radial-gradient(circle at top right, #1a1230 0%, var(--bg) 45%);
    color: var(--text);
    min-height: 100vh;
    padding: 18px;
  }
  .header {
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
    gap: 12px; background: var(--panel); border: 1px solid var(--border);
    border-radius: 12px; padding: 14px 18px; margin-bottom: 16px;
  }
  .title-block h1 { font-size: 1.25rem; display: flex; align-items: center; gap: 8px; }
  .title-block p { color: var(--muted); font-size: 0.85rem; margin-top: 3px; }
  .badges { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
  .badge {
    font-size: 0.78rem; padding: 5px 10px; border-radius: 999px;
    border: 1px solid var(--border); background: var(--panel-alt); font-weight: 600;
  }
  .badge.ok { border-color: rgba(16,185,129,0.5); color: #34d399; }
  .badge.orange { border-color: rgba(255,122,24,0.5); color: #ff9c4d; }
  .badge.purple { border-color: rgba(155,109,255,0.5); color: #c4a7ff; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(380px, 1fr)); gap: 16px; margin-bottom: 16px; }
  .card {
    background: var(--panel); border: 1px solid var(--border);
    border-radius: 12px; padding: 16px; display: flex; flex-direction: column; gap: 12px;
  }
  .card-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 10px; }
  .card-head h2 { font-size: 1.05rem; }
  .spec-tag { font-family: monospace; font-size: 0.75rem; color: var(--cyan); background: rgba(34,211,238,0.08); padding: 3px 8px; border-radius: 6px; }
  .metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
  .metric { background: var(--panel-alt); border: 1px solid var(--border); border-radius: 8px; padding: 10px; }
  .metric .label { font-size: 0.72rem; color: var(--muted); text-transform: uppercase; }
  .metric .val { font-size: 1.02rem; font-weight: 700; margin-top: 3px; font-family: monospace; }
  .btn-group { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
  button {
    cursor: pointer; border: 1px solid var(--border); border-radius: 8px;
    padding: 9px 10px; font-size: 0.8rem; font-weight: 600; color: var(--text);
    background: var(--panel-alt); transition: all 0.15s ease; text-align: left;
  }
  button:hover { border-color: var(--accent-orange); transform: translateY(-1px); }
  button.btn-safe { border-left: 3px solid var(--green); }
  button.btn-veto { border-left: 3px solid var(--red); }
  button.btn-swap { background: linear-gradient(135deg, rgba(255,122,24,0.18), rgba(155,109,255,0.18)); border-color: var(--accent-purple); }
  button.btn-scare { background: linear-gradient(135deg, rgba(239,68,68,0.22), rgba(255,122,24,0.18)); border-color: var(--red); text-align: center; }
  button.btn-ghost-reset { border-color: var(--border); text-align: center; color: var(--muted); }
  @keyframes ghostFloat {
    0%, 100% { transform: translateY(0px) rotate(-2deg); }
    50% { transform: translateY(-5px) rotate(2deg); }
  }
  @keyframes haloPulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(255,122,24,0.55); border-color: var(--accent-orange); }
    50% { box-shadow: 0 0 0 7px rgba(255,122,24,0); border-color: #ffd166; }
  }
  .ghost-bar {
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 14px;
    background: linear-gradient(90deg, rgba(155,109,255,0.12), rgba(255,122,24,0.08));
    border: 1px solid rgba(155,109,255,0.45); border-radius: 12px; padding: 12px 16px; margin-bottom: 16px;
  }
  .ghost-left { display: flex; align-items: center; gap: 14px; flex: 1; min-width: 280px; }
  .ghost-avatar {
    font-size: 2rem; line-height: 1; animation: ghostFloat 2.8s ease-in-out infinite;
    filter: drop-shadow(0 0 10px rgba(155,109,255,0.55));
  }
  .ghost-speech strong { color: #ffd166; font-size: 0.9rem; }
  .ghost-speech p { color: var(--text); font-size: 0.85rem; margin-top: 3px; line-height: 1.35; }
  .ghost-actions { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
  .tour-pill {
    font-size: 0.76rem; font-weight: 700; padding: 5px 10px; border-radius: 999px;
    background: rgba(255,209,102,0.14); border: 1px solid rgba(255,209,102,0.45); color: #ffd166;
  }
  button.tap-next { position: relative; animation: haloPulse 1.6s infinite; background: #1c2438; }
  .tap-badge {
    display: none; position: absolute; top: -9px; right: 8px; background: var(--accent-orange);
    color: #090b10; font-size: 0.65rem; font-weight: 800; padding: 2px 6px; border-radius: 999px;
  }
  button.tap-next .tap-badge { display: inline-block; }
  .quip-banner {
    background: rgba(155,109,255,0.12); border-left: 3px solid var(--accent-purple);
    padding: 8px 10px; border-radius: 6px; margin-top: 6px; color: #e9d5ff; font-size: 0.8rem;
  }
  .drawer { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 16px; }
  .log-box {
    background: #06080d; border: 1px solid var(--border); border-radius: 8px;
    padding: 10px; font-family: monospace; font-size: 0.78rem; max-height: 250px; overflow-y: auto; line-height: 1.45;
  }
  .verdict-pill { display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 0.72rem; font-weight: 700; }
  .verdict-pass { background: rgba(16,185,129,0.2); color: #34d399; }
  .verdict-fail { background: rgba(239,68,68,0.2); color: #f87171; }
  .clause-item { border-bottom: 1px solid #1b2234; padding: 6px 0; }
</style>
</head>
<body>
  <div class="header">
    <div class="title-block">
      <h1>💀 BoneCore-SDD — Dual-Brain Skeleton Crew Cockpit</h1>
      <p>1 Domain-Agnostic Core (<code>src/skeleton_core/</code>) hot-swapping <code>.kiro/specs/domains/*.md</code> across 2 live apps</p>
    </div>
    <div class="badges">
      <span id="active-domain-badge" class="badge orange">Active Spec: loading...</span>
      <span id="hotswap-badge" class="badge purple">Hot-Swap: 0.00ms</span>
      <span id="chain-badge" class="badge ok">WAL Chain: VERIFIED</span>
      <button id="btn-hotswap" class="btn-swap" onclick="hotSwapNext()"><span class="tap-badge">TAP NEXT 👉</span>⚡ Hot-Swap Spec Pack</button>
    </div>
  </div>

  <!-- SPEC-TER: THE GUIDING GHOST -->
  <div class="ghost-bar">
    <div class="ghost-left">
      <div class="ghost-avatar" aria-hidden="true">👻</div>
      <div class="ghost-speech">
        <strong>Spec-ter (Your Guiding Ghost): <span id="tour-step-label">Ready to Haunt!</span></strong>
        <p id="ghost-bubble">Boo! I guard both payment ledgers and ER wards using one Kiro EARS skeleton. Follow the glowing <strong>TAP NEXT 👉</strong> button to see me work!</p>
      </div>
    </div>
    <div class="ghost-actions">
      <span id="tour-pill" class="tour-pill">Guided Haunt: Step 1 / 4</span>
      <button class="btn-scare" onclick="scareMe()">👻 Scare Me (Random Attack)</button>
      <button class="btn-ghost-reset" onclick="resetTour()">↺ Reset Tour</button>
    </div>
  </div>

  <div class="grid">
    <!-- APP 1: FINTECH -->
    <div class="card">
      <div class="card-head">
        <h2>🏦 App 1: AegisLedger (FinTech)</h2>
        <span class="spec-tag">.kiro/specs/domains/fintech_ledger.md</span>
      </div>
      <div class="metrics" id="fintech-metrics"></div>
      <div class="btn-group">
        <button id="btn-fin-valid" class="btn-safe" onclick="sendWire('treasury_vault','merchant_alpha',1250000,'demo-wire-'+Date.now(),'step1')">
          <span class="tap-badge">TAP NEXT 👉</span>
          ✅ Valid $12,500 Wire<br><small style="color:var(--muted)">FIN-E01 & FIN-E02 Conservation</small>
        </button>
        <button id="btn-fin-vel" class="btn-veto" onclick="sendWire('treasury_vault','merchant_alpha',8500000,'vel-veto-'+Date.now(),'step2')">
          <span class="tap-badge">TAP NEXT 👉</span>
          🛡️ Trigger $85,000 Velocity Veto<br><small style="color:var(--muted)">Exceeds $50,000 FIN-E01 Limit</small>
        </button>
        <button id="btn-fin-replay" class="btn-veto" onclick="triggerReplay()">
          🔁 Trigger Double-Spend Replay<br><small style="color:var(--muted)">Duplicate Idempotency Key (FIN-IF01)</small>
        </button>
        <button id="btn-fin-overdraft" class="btn-veto" onclick="sendWire('vendor_beta','escrow_reserve',2500000,'overdraft-'+Date.now())">
          🚫 Attempt Account Overdraft<br><small style="color:var(--muted)">$25k from $10k vendor_beta (FIN-IF01)</small>
        </button>
      </div>
    </div>

    <!-- APP 2: CLINICAL ER -->
    <div class="card">
      <div class="card-head">
        <h2>🏥 App 2: PulseTriage (Clinical ER)</h2>
        <span class="spec-tag">.kiro/specs/domains/clinical_triage.md</span>
      </div>
      <div class="metrics" id="clinical-metrics"></div>
      <div class="btn-group">
        <button id="btn-clin-valid" class="btn-safe" onclick="sendTriage('ER-104',70,86,138,84,'epinephrine',1.0,[],true)">
          ✅ Admit ESI-1 Critical + Epi<br><small style="color:var(--muted)">CLIN-E01 Acuity & ICU Bed Lock</small>
        </button>
        <button id="btn-clin-morphine" class="btn-veto" onclick="sendTriage('ER-105',65,91,118,105,'morphine',40.0,[],false,'step4')">
          <span class="tap-badge">TAP NEXT 👉</span>
          ☠️ Veto Lethal Morphine Dose<br><small style="color:var(--muted)">0.615 mg/kg &gt; 0.20 safe (CLIN-IF01)</small>
        </button>
        <button id="btn-clin-allergy" class="btn-veto" onclick="sendTriage('ER-106',75,95,102,118,'amoxicillin',500.0,['penicillin'],false)">
          ⚠️ Veto Penicillin Cross-Allergy<br><small style="color:var(--muted)">Contraindication Guard (CLIN-IF01)</small>
        </button>
        <button id="btn-clin-icu" class="btn-veto" onclick="exhaustIcu()">
          🛏️ Test ICU Bed Exhaustion<br><small style="color:var(--muted)">Zero Double-Booking Lock (CLIN-E02)</small>
        </button>
      </div>
    </div>
  </div>

  <div class="drawer">
    <div class="card">
      <div class="card-head">
        <h2>🤖 System-2 Kiro Crew & Last Verdict</h2>
        <span class="spec-tag">@planner → @builder → @verifier</span>
      </div>
      <div id="crew-trace-box" class="log-box">Waiting for execution...</div>
    </div>
    <div class="card">
      <div class="card-head">
        <h2>🔐 SHA-256 WAL Audit Ledger</h2>
        <span class="spec-tag">SQLite WAL Hash Chain</span>
      </div>
      <div id="audit-log-box" class="log-box">No events yet.</div>
    </div>
  </div>

<script>
let currentDomain = 'fintech_ledger';
let lastReplayKey = 'replay-fixed-key-01';
let tourStep = 1;

const TOUR_GUIDE = {
  1: { btn: 'btn-fin-valid', label: 'Step 1/4: Settle a clean FinTech wire', prompt: 'Tap "✅ Valid $12,500 Wire" first — let us move some ghost gold legally!' },
  2: { btn: 'btn-fin-vel', label: 'Step 2/4: Try breaking the $50k EARS cap', prompt: 'Nice! Now tap "🛡️ Trigger $85,000 Velocity Veto" and watch System-1 slam the vault door.' },
  3: { btn: 'btn-hotswap', label: 'Step 3/4: Hot-swap from Payment Ledger to ER in <5ms', prompt: 'Boom! Now tap "⚡ Hot-Swap Spec Pack" to morph this exact engine into a Clinical ER monitor.' },
  4: { btn: 'btn-clin-morphine', label: 'Step 4/4: Catch a lethal ER overdose', prompt: 'Zero code changed! Tap "☠️ Veto Lethal Morphine Dose" to save the patient via CLIN-IF01.' },
  5: { btn: null, label: 'Tour Complete! Try "👻 Scare Me"', prompt: 'Haunt tour complete! Both worlds share one zero-leakage BoneCore. Tap "👻 Scare Me" or any button to play!' }
};

const GHOST_QUIPS = {
  'APPROVED': '👻 Smooth operator! EARS invariants passed and the SHA-256 chain just grew another bone.',
  'VELOCITY_LIMIT_EXCEEDED_VETO': '👻 Nice try, Phantom Whale! Trying to wire $85k past a $50k FIN-E01 cap? Not in my haunted ledger!',
  'IDEMPOTENCY_REPLAY_VETO': '👻 Déjà boo! You already sent that idempotency key — double-spending stays six feet under.',
  'OVERDRAFT_CONSERVATION_VETO': '👻 Empty pockets detected! You cannot conjure gold out of thin air — conservation law holds!',
  'LETHAL_DOSAGE_VETO': '👻 WHOA, Dr. Frankenstein! 40mg of morphine for a 65kg patient?! My System-1 guard just saved a life.',
  'CLINICAL_CONTRAINDICATION_VETO': '👻 Anaphylaxis alert! Amoxicillin on a penicillin allergy? Prescribe that to a ghost, not a human!',
  'ICU_CAPACITY_EXHAUSTED_VETO': '👻 Full house in the ICU! Zero double-booking allowed — even ghosts have to wait in triage.'
};

function updateTourSpotlight() {
  document.querySelectorAll('button.tap-next').forEach(el => el.classList.remove('tap-next'));
  const stepCfg = TOUR_GUIDE[tourStep] || TOUR_GUIDE[5];
  document.getElementById('tour-pill').textContent = tourStep <= 4 ? `Guided Haunt: Step ${tourStep} / 4` : 'Guided Haunt: Complete 🎉';
  document.getElementById('tour-step-label').textContent = stepCfg.label;
  if (stepCfg.btn) {
    const target = document.getElementById(stepCfg.btn);
    if (target) target.classList.add('tap-next');
  }
}

function resetTour() {
  tourStep = 1;
  document.getElementById('ghost-bubble').innerHTML = TOUR_GUIDE[1].prompt;
  updateTourSpotlight();
}

async function api(path, payload) {
  const opts = payload ? {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(payload)
  } : {};
  const res = await fetch(path, opts);
  return await res.json();
}

function render(state, overrideGhostText) {
  const eng = state.engine_status;
  const fin = state.fintech_state;
  const clin = state.clinical_state;
  currentDomain = eng.active_domain_id || 'fintech_ledger';

  document.getElementById('active-domain-badge').textContent = 'Active Spec: ' + currentDomain;
  document.getElementById('hotswap-badge').textContent = 'Hot-Swap: ' + eng.last_hotswap_ms + ' ms';
  document.getElementById('chain-badge').textContent =
    'WAL Chain: ' + (eng.audit_chain.valid ? 'VERIFIED' : 'BROKEN') + ' (' + eng.audit_chain.length + ' blocks)';

  document.getElementById('fintech-metrics').innerHTML = `
    <div class="metric"><div class="label">Treasury Vault</div><div class="val">$${fin.accounts_usd.treasury_vault.toLocaleString()}</div></div>
    <div class="metric"><div class="label">Merchant Alpha</div><div class="val">$${fin.accounts_usd.merchant_alpha.toLocaleString()}</div></div>
    <div class="metric"><div class="label">Conservation</div><div class="val" style="color:${fin.conservation_intact ? '#34d399':'#f87171'}">${fin.conservation_intact ? 'INTACT' : 'DRIFT'} (${fin.settled_count} ok / ${fin.vetoed_count} veto)</div></div>
  `;

  document.getElementById('clinical-metrics').innerHTML = `
    <div class="metric"><div class="label">ICU Beds Free</div><div class="val">${clin.available_icu_beds} / ${clin.total_icu_beds}</div></div>
    <div class="metric"><div class="label">Admitted ER</div><div class="val">${clin.admitted_count}</div></div>
    <div class="metric"><div class="label">Safety Vetoes</div><div class="val" style="color:#ff9c4d">${clin.vetoed_count} blocked</div></div>
  `;

  if (state.last_execution) {
    const ex = state.last_execution;
    const v = ex.verdict;
    const c = ex.crew_trace;
    const quip = GHOST_QUIPS[v.code] || '👻 EARS invariant evaluated!';
    document.getElementById('crew-trace-box').innerHTML = `
      <div><span class="verdict-pill ${v.allowed ? 'verdict-pass':'verdict-fail'}">${v.code}</span> (${v.latency_ms} ms) — ${ex.app_name}</div>
      <div class="quip-banner">${quip}</div>
      <div style="margin-top:6px;color:#cbd5e1">${v.reason}</div>
      <div style="margin-top:8px;color:#93a4c3"><strong>@planner EARS:</strong> ${c.planner_clauses.join(', ')}</div>
      <div style="color:#93a4c3"><strong>@builder:</strong> ${c.builder_plan}</div>
      <div style="color:#93a4c3"><strong>@verifier:</strong> ${c.verifier_status}</div>
    `;
    const nextHint = tourStep <= 4 ? ` Next: ${TOUR_GUIDE[tourStep].prompt}` : '';
    document.getElementById('ghost-bubble').textContent = overrideGhostText || `${quip}${nextHint}`;
  } else if (overrideGhostText) {
    document.getElementById('ghost-bubble').textContent = overrideGhostText;
  }

  const events = eng.recent_events || [];
  document.getElementById('audit-log-box').innerHTML = events.length ? events.map(ev => `
    <div class="clause-item">
      <span class="verdict-pill ${ev.verdict.allowed ? 'verdict-pass':'verdict-fail'}">#${ev.seq} ${ev.verdict.code}</span>
      <strong>${ev.domain_id}</strong> :: ${ev.operation}
      <div style="color:#64748b;font-size:0.72rem">sha256: ${ev.record_hash.slice(0,28)}...</div>
    </div>
  `).join('') : 'No audit blocks recorded yet.';

  updateTourSpotlight();
}

async function refresh() { render(await api('/api/state')); }
async function hotSwapNext() {
  const next = currentDomain === 'fintech_ledger' ? 'clinical_triage' : 'fintech_ledger';
  const res = await api('/api/hotswap', {domain_id: next});
  if (tourStep === 3) tourStep = 4;
  render(res.state, `👻 Shifted shapes in ${res.hotswap_ms} ms to ${res.app_name}! ${TOUR_GUIDE[tourStep].prompt}`);
}
async function sendWire(sender, receiver, amount_cents, idempotency_key, tourTag) {
  const res = await api('/api/fintech/transfer', {sender, receiver, amount_cents, idempotency_key});
  if (tourTag === 'step1' && tourStep === 1) tourStep = 2;
  if (tourTag === 'step2' && tourStep === 2) tourStep = 3;
  render(res.state);
}
async function triggerReplay() {
  await sendWire('treasury_vault', 'merchant_alpha', 250000, lastReplayKey);
  await sendWire('treasury_vault', 'merchant_alpha', 250000, lastReplayKey);
}
async function sendTriage(patient_id, weight_kg, spo2_pct, heart_rate_bpm, systolic_bp, medication, dose_mg, allergies, request_icu_bed, tourTag) {
  const res = await api('/api/clinical/triage', {
    patient_id, weight_kg, spo2_pct, heart_rate_bpm, systolic_bp,
    medication, dose_mg, allergies, request_icu_bed
  });
  if (tourTag === 'step4' && tourStep === 4) tourStep = 5;
  render(res.state);
}
async function exhaustIcu() {
  for (let i = 0; i < 4; i++) {
    await sendTriage('ER-BURST-' + i, 70, 85, 145, 82, 'epinephrine', 1.0, [], true);
  }
}
async function scareMe() {
  const scares = [
    () => sendWire('treasury_vault', 'merchant_alpha', 8500000, 'scare-vel-' + Date.now()),
    () => sendWire('vendor_beta', 'escrow_reserve', 2500000, 'scare-ovd-' + Date.now()),
    () => sendTriage('ER-SCARE-1', 65, 91, 118, 105, 'morphine', 40.0, [], false),
    () => sendTriage('ER-SCARE-2', 75, 95, 102, 118, 'amoxicillin', 500.0, ['penicillin'], false)
  ];
  await scares[Math.floor(Math.random() * scares.length)]();
}
refresh();
</script>
</body>
</html>
"""


def create_server(
    host: str = "127.0.0.1",
    port: int = 8090,
    portal: BoneCorePortal | None = None,
) -> tuple[ThreadingHTTPServer, BoneCorePortal]:
    """Instantiate a ThreadingHTTPServer bound to a BoneCorePortal controller."""
    active_portal = portal or BoneCorePortal()

    class RequestHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            return

        def _send_json(self, status: int, data: dict[str, Any]) -> None:
            raw = json.dumps(data).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def _read_json_body(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            return json.loads(raw.decode("utf-8"))

        def do_GET(self) -> None:
            if self.path == "/" or self.path.startswith("/?"):
                html = DASHBOARD_HTML.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(html)))
                self.end_headers()
                self.wfile.write(html)
                return
            if self.path == "/api/state":
                self._send_json(200, active_portal.get_full_state())
                return
            self._send_json(404, {"error": f"Not found: {self.path}"})

        def do_POST(self) -> None:
            try:
                body = self._read_json_body()
                if self.path == "/api/hotswap":
                    self._send_json(200, active_portal.handle_hotswap(str(body["domain_id"])))
                    return
                if self.path == "/api/fintech/transfer":
                    self._send_json(200, active_portal.handle_fintech_transfer(body))
                    return
                if self.path == "/api/clinical/triage":
                    self._send_json(200, active_portal.handle_clinical_triage(body))
                    return
                self._send_json(404, {"error": f"Not found: {self.path}"})
            except Exception as exc:
                self._send_json(400, {"error": str(exc)})

    server = ThreadingHTTPServer((host, port), RequestHandler)
    return server, active_portal


def run_smoke_test() -> int:
    """Boot ephemeral HTTP server, verify dashboard & dual-app endpoints, then shut down."""
    server, portal = create_server(host="127.0.0.1", port=0)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{port}"
        with urllib.request.urlopen(f"{base}/") as resp:
            html = resp.read().decode("utf-8")
            assert resp.status == 200 and "BoneCore-SDD" in html

        req = urllib.request.Request(
            f"{base}/api/fintech/transfer",
            data=json.dumps(
                {
                    "sender": "treasury_vault",
                    "receiver": "merchant_alpha",
                    "amount_cents": 500_000,
                    "idempotency_key": "smoke-wire-1",
                }
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            fin_out = json.loads(resp.read().decode("utf-8"))
            assert fin_out["execution"]["verdict"]["allowed"] is True

        req2 = urllib.request.Request(
            f"{base}/api/clinical/triage",
            data=json.dumps(
                {
                    "patient_id": "ER-SMOKE",
                    "weight_kg": 70.0,
                    "spo2_pct": 88.0,
                    "heart_rate_bpm": 140,
                    "systolic_bp": 85,
                    "medication": "morphine",
                    "dose_mg": 40.0,
                    "allergies": [],
                    "request_icu_bed": False,
                }
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req2) as resp:
            clin_out = json.loads(resp.read().decode("utf-8"))
            assert clin_out["execution"]["verdict"]["allowed"] is False
            assert clin_out["execution"]["verdict"]["code"] == "LETHAL_DOSAGE_VETO"

        print(
            f"[Web Smoke Test PASS] Dashboard + FinTech + Clinical API verified on ephemeral port {port}; "
            f"WAL chain length={portal.engine.audit_store.verify_chain_integrity()[1]}."
        )
        return 0
    finally:
        server.shutdown()
        server.server_close()


def main() -> int:
    parser = argparse.ArgumentParser(description="BoneCore-SDD Split-Screen Dual-App Web Server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8090)
    parser.add_argument("--smoke-test", action="store_true", help="Run headless HTTP smoke test and exit")
    args = parser.parse_args()

    if args.smoke_test:
        return run_smoke_test()

    server, _ = create_server(host=args.host, port=args.port)
    print(f"🎃 BoneCore-SDD Split-Screen Cockpit running at http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
