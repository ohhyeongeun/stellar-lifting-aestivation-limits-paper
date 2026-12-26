# Stellar Lifting, Aestivation, and Expansion-Horizon Limits

[![License: CC BY 4.0](https://img.shields.io/badge/Paper-CC--BY--4.0-blue.svg)](LICENSE)
[![License: MIT](https://img.shields.io/badge/Code-MIT-green.svg)](LICENSE)

Working paper repository analyzing fundamental physical limits on far-future civilizations: solar star lifting vs. rest-mass bounds, nearby stellar neighborhood energy budgets, Landauer/Margolus–Levitin/Bekenstein computation bounds under the aestivation hypothesis, and flat $\Lambda$CDM expansion horizons.

## Canonical Metadata

- **Author:** Hyeon-Geun Oh (오현근)
- **Affiliation:** Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea
- **ORCID:** [https://orcid.org/0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)
- **Version:** `0.1.0` (`2026-12-20`)
- **Licensing:** Dual-licensed — **MIT** for source code (`src/`, `tests/`, `Formalization/`) and **CC-BY-4.0** for manuscript prose, tables, and documentation (`paper/`, `PAPER.md`, `README.md`). See [`LICENSE`](LICENSE). `CITATION.cff` uses single SPDX string `CC-BY-4.0` for Zenodo compatibility.

## Repository Structure

```text
├── src/
│   └── stellar_budget.py                     # Reproducible physics, catalog & cosmology model
├── tests/
│   └── test_stellar_budget.py                # pytest verification suite (9/9 passing)
├── Formalization/
│   └── StellarAestivationInvariants.lean     # Pure Lean 4.37.1 proofs (0 Mathlib, 0 sorry, 0 axiom)
├── paper/
│   ├── paper.tex                             # Full LaTeX manuscript
│   └── references.bib                        # 24 verified BibTeX references
├── submission/
│   └── PREPRINT_CHECKLIST.md                 # Preprint & Zenodo readiness checklist (unreleased)
├── PAPER.md                                  # GitHub-readable manuscript summary
├── CITATION.cff                              # Citation metadata (single SPDX: CC-BY-4.0)
├── LICENSE                                   # Dual license (MIT code + CC-BY-4.0 paper)
└── .gitignore
```

## Quick Verification

```bash
# 1. Run Python model and unit tests
python3 src/stellar_budget.py
pytest -v

# 2. Verify pure Lean 4.37.1 invariants (no Mathlib, no sorry, no custom axioms)
lean Formalization/StellarAestivationInvariants.lean

# 3. Compile LaTeX manuscript
cd paper && pdflatex paper.tex && bibtex paper && pdflatex paper.tex && pdflatex paper.tex
```

## Scope & Caveats

- Theoretical bounds (Landauer, Margolus–Levitin, Bekenstein, and rest-mass $mc^2$) represent **fundamental physical upper limits**, not engineering forecasts.
- Pure Lean 4 proofs verify **internal order-theoretic and discrete mathematical invariants** of the model, not empirical astrophysical validity.

## AI-Assistance Disclosure

AI assistance was used to draft manuscript text, implement the reproducible Python script and unit tests, assemble verified BibTeX entries, and write pure Lean 4 invariant proofs. All numerical outputs, tests, Lean 4 proofs, and LaTeX builds were verified directly by execution.

---

**중국어판 / 中文译本:** [PDF](paper/paper.zh.pdf) · [LaTeX](paper/paper.zh.tex) — 내용이 다르면 영어판을 따릅니다. 内容如有出入，以英文版为准。
