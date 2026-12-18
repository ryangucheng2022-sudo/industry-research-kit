"""Offline unit tests for industry-research-kit."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = ROOT / "scripts" / "validate_research_pack.py"


class TestIndustryResearchKit(unittest.TestCase):
    def test_bundled_example_pack_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(VALIDATOR), "--dir", str(ROOT / "references")],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        doc = json.loads(proc.stdout)
        self.assertTrue(doc["passed"], doc)
        self.assertGreaterEqual(doc["ledger_rows"], 10)
        self.assertGreaterEqual(doc["model_rows"], 6)

    def test_validator_catches_missing_url_on_grade_a_source(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)
            (p / "industry-report-test.md").write_text("# Demo\n", encoding="utf-8")
            (p / "quality-gate-test.md").write_text("# QA\n", encoding="utf-8")
            (p / "market-model-test.csv").write_text("scenario,year,market_usd_m\nBase,2025,100\n", encoding="utf-8")
            (p / "evidence-ledger-test.csv").write_text(
                "source_id,claim,publisher,published_at,retrieved_at,region,metric,value,unit,evidence_grade,confidence,url,notes\n"
                "S001,Test claim,Org,,2026-11-06,Global,m,1,u,A,high,,missing url\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(VALIDATOR), "--dir", str(p)],
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(proc.returncode, 0)
            doc = json.loads(proc.stdout)
            self.assertFalse(doc["passed"])
            self.assertTrue(any("missing url" in e for e in doc["errors"]))


if __name__ == "__main__":
    unittest.main()
