#!/usr/bin/env python3
"""Validate an auditable industry-research deliverable pack (stdlib only)."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_LEDGER_COLS = {
    "source_id",
    "claim",
    "publisher",
    "retrieved_at",
    "region",
    "metric",
    "value",
    "evidence_grade",
    "confidence",
    "url",
}

REQUIRED_MODEL_COLS = {
    "scenario",
    "year",
    "market_usd_m",
}


def validate_pack(pack_dir: Path) -> dict[str, Any]:
    errors: list[str] = []
    if not pack_dir.is_dir():
        return {"passed": False, "errors": [f"Directory not found: {pack_dir}"]}

    ledgers = sorted(pack_dir.glob("evidence-ledger*.csv")) + sorted(pack_dir.glob("evidence_ledger*.csv"))
    models = sorted(pack_dir.glob("market-model*.csv")) + sorted(pack_dir.glob("market_model*.csv"))
    reports = sorted(pack_dir.glob("industry-report*.md")) + sorted(pack_dir.glob("industry_report*.md"))
    gates = sorted(pack_dir.glob("quality-gate*.md")) + sorted(pack_dir.glob("quality_gate*.md"))

    if not ledgers:
        errors.append("Missing evidence-ledger*.csv")
    if not models:
        errors.append("Missing market-model*.csv")
    if not reports:
        errors.append("Missing industry-report*.md")
    if not gates:
        errors.append("Missing quality-gate*.md")

    source_ids: set[str] = set()
    ledger_rows = 0
    for lp in ledgers:
        with lp.open("r", encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            cols = set(reader.fieldnames or [])
            missing_cols = sorted(REQUIRED_LEDGER_COLS - cols)
            if missing_cols:
                errors.append(f"{lp.name} missing required columns: {missing_cols}")
                continue
            for idx, row in enumerate(reader, start=2):
                ledger_rows += 1
                sid = (row.get("source_id") or "").strip()
                if not sid:
                    errors.append(f"{lp.name}:{idx} empty source_id")
                elif sid in source_ids:
                    errors.append(f"{lp.name}:{idx} duplicate source_id={sid!r}")
                else:
                    source_ids.add(sid)

                grade = (row.get("evidence_grade") or "").strip()
                if grade in {"A", "B", "C", "D"} and not (row.get("url") or "").strip():
                    errors.append(f"{lp.name}:{idx} external source {sid} (grade={grade}) missing url")
                if not (row.get("retrieved_at") or "").strip():
                    errors.append(f"{lp.name}:{idx} {sid} missing retrieved_at")

    model_rows = 0
    for mp in models:
        with mp.open("r", encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            cols = set(reader.fieldnames or [])
            missing_cols = sorted(REQUIRED_MODEL_COLS - cols)
            if missing_cols:
                errors.append(f"{mp.name} missing required columns: {missing_cols}")
                continue
            for idx, row in enumerate(reader, start=2):
                model_rows += 1
                try:
                    float((row.get("market_usd_m") or "").strip())
                    int((row.get("year") or "").strip())
                except ValueError:
                    errors.append(f"{mp.name}:{idx} invalid numeric year/market_usd_m")

    return {
        "passed": len(errors) == 0,
        "pack_dir": str(pack_dir),
        "ledger_rows": ledger_rows,
        "model_rows": model_rows,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Validate an industry-research-kit deliverable directory.")
    ap.add_argument("--dir", type=Path, required=True, help="Directory containing report, ledger, model, and QA gate")
    args = ap.parse_args(argv)
    res = validate_pack(args.dir.resolve())
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
