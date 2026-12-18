# industry-research-kit

[中文文档](README.zh-CN.md)

An AI Agent Skill and validation toolkit for **traceable, auditable industry & sub-sector market research** — pairing an evidence ledger, definition dictionary, bottom-up TAM/SAM/SOM market model, four-layer claim separation (**Fact / Estimate / Judgment / Recommendation**), and **Q1–Q7 quality gates** (with a complete worked AI/HPC Power Management IC example).

## Key Features

- **Strict Evidence Ledger (`evidence-ledger*.csv`)**: Every cited claim carries `source_id`, `url`, `published_at`, `retrieved_at`, `region`, `metric`, `unit`, `evidence_grade` (`A/B/C/D` vs `Model`), and `confidence`. Never average conflicting third-party numbers blindly.
- **Bottom-Up Market Sizing (`market-model*.csv`)**: Models `Units × Content per System × ASP × Adoption` across value-chain tiers with Low/Base/High scenarios and explicit exclusions (never substituting top-level server/AI industry revenue for chip/component SAM).
- **Four-Layer Claim Separation & Sensitivity Firewall**: Explicitly separates public facts, model estimates, analytical judgments, and internal strategic implications (kept in controlled appendices, excluded from public editions).
- **Q1–Q7 Release Gates & Pack Validator (`scripts/validate_research_pack.py`)**: Verifies ledger completeness, duplicate `source_id` guards, external URL provenance on Grade A–D citations, and valid numeric scenario models.

## Quick Start

```bash
# Validate the bundled worked example (references/)
python3 scripts/validate_research_pack.py --dir references

# Run unit tests (Python 3.10+, stdlib only)
python3 -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
