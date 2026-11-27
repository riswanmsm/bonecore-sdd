"""
SQLite WAL Cryptographic Hash-Chained Audit Store (EARS Requirement U-01).
Maintains a tamper-evident SHA-256 chain across every approved or vetoed operation.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


GENESIS_HASH = "0" * 64


def canonical_json(data: Any) -> str:
    """Deterministic JSON encoding for cryptographic hashing and roundtrip serialization."""
    return json.dumps(data, sort_keys=True, separators=(",", ":"), default=str)


class WALAuditStore:
    """Thread-safe SQLite WAL audit ledger with SHA-256 hash chaining."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self.db_path = str(db_path)
        self._lock = threading.RLock()
        if self.db_path != ":memory:":
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        with self._lock:
            if self.db_path != ":memory:":
                self._conn.execute("PRAGMA journal_mode=WAL;")
            self._conn.execute("PRAGMA synchronous=NORMAL;")
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS audit_ledger (
                    seq INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp_utc TEXT NOT NULL,
                    domain_id TEXT NOT NULL,
                    operation TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    verdict_json TEXT NOT NULL,
                    prev_hash TEXT NOT NULL,
                    record_hash TEXT NOT NULL
                )
                """
            )
            self._conn.commit()

    @staticmethod
    def compute_record_hash(
        seq: int,
        timestamp_utc: str,
        domain_id: str,
        operation: str,
        payload_json: str,
        verdict_json: str,
        prev_hash: str,
    ) -> str:
        """Compute deterministic SHA-256 block hash linking to prev_hash."""
        envelope = canonical_json(
            {
                "seq": seq,
                "timestamp_utc": timestamp_utc,
                "domain_id": domain_id,
                "operation": operation,
                "payload_json": payload_json,
                "verdict_json": verdict_json,
                "prev_hash": prev_hash,
            }
        )
        return hashlib.sha256(envelope.encode("utf-8")).hexdigest()

    def append_event(
        self,
        domain_id: str,
        operation: str,
        payload: dict[str, Any],
        verdict: dict[str, Any],
    ) -> dict[str, Any]:
        """Append a state transition or veto verdict to the hash-chained WAL ledger."""
        with self._lock:
            cur = self._conn.execute(
                "SELECT seq, record_hash FROM audit_ledger ORDER BY seq DESC LIMIT 1"
            )
            last = cur.fetchone()
            next_seq = 1 if last is None else int(last["seq"]) + 1
            prev_hash = GENESIS_HASH if last is None else str(last["record_hash"])

            ts = datetime.now(timezone.utc).isoformat()
            payload_json = canonical_json(payload)
            verdict_json = canonical_json(verdict)
            record_hash = self.compute_record_hash(
                next_seq, ts, domain_id, operation, payload_json, verdict_json, prev_hash
            )

            self._conn.execute(
                """
                INSERT INTO audit_ledger (
                    seq, timestamp_utc, domain_id, operation,
                    payload_json, verdict_json, prev_hash, record_hash
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (next_seq, ts, domain_id, operation, payload_json, verdict_json, prev_hash, record_hash),
            )
            self._conn.commit()
            return {
                "seq": next_seq,
                "timestamp_utc": ts,
                "domain_id": domain_id,
                "operation": operation,
                "prev_hash": prev_hash,
                "record_hash": record_hash,
            }

    def verify_chain_integrity(self) -> tuple[bool, int]:
        """Verify every block hash and prev_hash pointer from genesis."""
        with self._lock:
            rows = self._conn.execute(
                "SELECT seq, timestamp_utc, domain_id, operation, payload_json, verdict_json, prev_hash, record_hash "
                "FROM audit_ledger ORDER BY seq ASC"
            ).fetchall()
            expected_prev = GENESIS_HASH
            for row in rows:
                if row["prev_hash"] != expected_prev:
                    return False, len(rows)
                recomputed = self.compute_record_hash(
                    int(row["seq"]),
                    row["timestamp_utc"],
                    row["domain_id"],
                    row["operation"],
                    row["payload_json"],
                    row["verdict_json"],
                    row["prev_hash"],
                )
                if recomputed != row["record_hash"]:
                    return False, len(rows)
                expected_prev = row["record_hash"]
            return True, len(rows)

    def list_recent_events(self, domain_id: str | None = None, limit: int = 25) -> list[dict[str, Any]]:
        """Return recent audit records ordered newest-first."""
        with self._lock:
            if domain_id:
                rows = self._conn.execute(
                    "SELECT * FROM audit_ledger WHERE domain_id = ? ORDER BY seq DESC LIMIT ?",
                    (domain_id, limit),
                ).fetchall()
            else:
                rows = self._conn.execute(
                    "SELECT * FROM audit_ledger ORDER BY seq DESC LIMIT ?",
                    (limit,),
                ).fetchall()
            return [
                {
                    "seq": int(r["seq"]),
                    "timestamp_utc": r["timestamp_utc"],
                    "domain_id": r["domain_id"],
                    "operation": r["operation"],
                    "payload": json.loads(r["payload_json"]),
                    "verdict": json.loads(r["verdict_json"]),
                    "prev_hash": r["prev_hash"],
                    "record_hash": r["record_hash"],
                }
                for r in rows
            ]

    def close(self) -> None:
        with self._lock:
            self._conn.close()
