# Preprint & Zenodo Release Checklist

- **Working Paper:** *Energetic, Computational, and Cosmological Upper Bounds on Far-Future Civilization* (`v0.1.0`)
- **Author:** Hyeon-Geun Oh (오현근)
- **ORCID:** https://orcid.org/0009-0007-6327-2520
- **Affiliation:** Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea
- **Status:** Working paper pushed to GitHub `main` — **Zenodo release NOT yet published**

## Pre-Release Verification

- [x] `src/stellar_budget.py` executes cleanly with reproducible IAU 2015 B3, CODATA, Fixsen (2009), and Planck 2018 constants.
- [x] `pytest -v` passes 9/9 tests (`tests/test_stellar_budget.py`).
- [x] `Formalization/StellarAestivationInvariants.lean` compiles under pure Lean 4.37.1 with 0 Mathlib, 0 `sorry`, and 0 custom `axiom`.
- [x] `paper/references.bib` contains 24 verified peer-reviewed / arXiv / IAU entries (zero fabricated citations).
- [x] `paper/paper.tex` compiles cleanly with `pdflatex` + `bibtex` (0 errors, 0 undefined citations).
- [x] `CITATION.cff` specifies single SPDX license string `"CC-BY-4.0"` for Zenodo ingestion.
- [x] Dual license (`MIT` code + `CC-BY-4.0` paper/figures) documented in `LICENSE` and `README.md`.
- [x] Canonical author metadata consistent across `paper/paper.tex`, `PAPER.md`, `README.md`, and `CITATION.cff`.
- [x] Explicit caveats separate theoretical physical limits from engineering predictions, and clarify Lean 4 verifies internal invariants only.
- [x] Explicit AI-assistance disclosure included in `paper/paper.tex`, `PAPER.md`, `README.md`, and this checklist.

## Pending Before Zenodo / arXiv Submission

- [ ] Author final scientific review and optional sensitivity analysis for evolving dark energy $w_0$–$w_a$ cosmologies.
- [ ] Optional figure generation (PDF/SVG vector plots) if targeting journal submission.
- [ ] Enable GitHub–Zenodo integration and tag `v0.1.0` when ready to mint a DOI.
