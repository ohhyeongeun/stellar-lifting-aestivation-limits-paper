# Energetic, Computational, and Cosmological Upper Bounds on Far-Future Civilization: Star Lifting, the Aestivation Hypothesis, and $\Lambda$CDM Expansion Horizons

**Author:** Hyeon-Geun Oh (오현근)  
**Affiliation:** Department of Cadastral Science, Cheongju University, Cheongju, Republic of Korea  
**ORCID:** https://orcid.org/0009-0007-6327-2520  
**Version:** 0.1.0 (Working Paper, 2026-12-20)  
**License:** CC-BY-4.0 (paper & figures) / MIT (code)

## Abstract

This working paper synthesizes four quantitative physical constraints on far-future civilizations: (1) solar maximum utilization versus **star lifting** down to $0.08\,M_\odot$, separating lifted hydrogen fusion yield from the total rest-mass bound ($mc^2$) and subtracting gravitational escape energy; (2) an aggregated budget for **24 nearby stellar and substellar objects** across 17 systems within $\sim 12$\,ly, scaled to the Milky Way and the gravitationally bound Local Group; (3) thermodynamic and quantum computation upper bounds (**Landauer**, **Margolus–Levitin**, **Bekenstein**) comparing the present CMB era ($T_{\mathrm{CMB},0} = 2.72548$\,K) against the asymptotic de Sitter horizon temperature ($T_{\mathrm{dS}} \approx 2.20 \times 10^{-30}$\,K) under the **aestivation hypothesis**; and (4) maximal expansion horizons under flat $\Lambda$CDM cosmology (Planck 2018 parameters).

All numbers are produced by `src/stellar_budget.py` (tested via `pytest`), and core discrete invariants are machine-checked in pure Lean 4.37.1 (`Formalization/StellarAestivationInvariants.lean`, 0 Mathlib, 0 `sorry`, 0 custom `axiom`).

## Key Quantitative Results

### 1. Solar Star Lifting ($M_\odot \to 0.08\,M_\odot$)

| Quantity | Value | Notes |
| --- | ---: | --- |
| Kardashev II baseline ($L_\odot$) | $3.828 \times 10^{26}$ W | IAU 2015 Resolution B3 |
| Photospheric escape energy ($GM_\odot/R_\odot$) | $1.908 \times 10^{11}$ J/kg | Minimum from surface |
| Surface lift cost ($0.92\,M_\odot$) | $3.490 \times 10^{41}$ J | $2.89 \times 10^7\,L_\odot \cdot \mathrm{yr}$ |
| Gross lifted H fusion ($X=0.71, \eta=0.007$) | $8.171 \times 10^{44}$ J | $0.457\%$ of $M_\odot c^2$ |
| Net lifted H fusion | $8.168 \times 10^{44}$ J | Lift/fusion ratio $= 4.27 \times 10^{-4}$ |
| Total solar rest-mass bound ($M_\odot c^2$) | $1.787 \times 10^{47}$ J | Theoretical ceiling |
| Extended main-sequence lifetime ($\alpha = 3.5$) | $5.52 \times 10^{12}$ yr | $552\times$ baseline |
| Extended main-sequence lifetime ($\alpha = 4.0$) | $1.95 \times 10^{13}$ yr | $1{,}953\times$ baseline |

### 2. Nearby Neighborhood & Cosmic Scaling

| Structure | Luminosity (W) | Lifted Fusion (J) | Rest-Mass Bound (J) |
| --- | ---: | ---: | ---: |
| Sun (1 star) | $3.828 \times 10^{26}$ | $8.171 \times 10^{44}$ | $1.787 \times 10^{47}$ |
| Nearby sample (24 objects, $\lesssim 12$ ly) | $1.408 \times 10^{28}$ | $9.469 \times 10^{45}$ | $2.491 \times 10^{48}$ |
| Milky Way ($\sim 2 \times 10^{11}$ stars) | $1.148 \times 10^{37}$ | $\sim 4.44 \times 10^{55}$ | $\sim 1.79 \times 10^{58}$ |
| Local Group (stellar / total dyn.) | $3.828 \times 10^{37}$ | $\sim 6.66 \times 10^{55}$ | $2.68\text{–}53.6 \times 10^{58}$ |

### 3. Aestivation Hypothesis & Computation Bounds

- **Landauer minimum ($T_{\mathrm{CMB},0} = 2.72548$ K):** $2.608 \times 10^{-23}$ J/bit
- **Landauer minimum ($T_{\mathrm{dS}} = 2.196 \times 10^{-30}$ K):** $2.101 \times 10^{-53}$ J/bit
- **Theoretical Landauer gain ($T_{\mathrm{CMB},0}/T_{\mathrm{dS}}$):** **$1.241 \times 10^{30}$**
- **Sun lifted fusion bits:** $3.13 \times 10^{67}$ (CMB) vs. $3.89 \times 10^{97}$ (de Sitter)
- **Margolus–Levitin bound ($4E/h$):** $6.037 \times 10^{33}$ ops s$^{-1}$ J$^{-1}$ ($2.31 \times 10^{60}$ ops s$^{-1}$ at $L_\odot$)
- **Bekenstein bound (1 kg, $R=1$ m):** $2.577 \times 10^{43}$ bits

*Caveat:* These bounds are fundamental physical upper limits, not engineering predictions. Bennett, Hanson & Riedel (2019) further challenge the necessity of aestivation when local negentropy reservoirs or reversible computing are available.

### 4. Maximal Expansion Horizons (Flat $\Lambda$CDM, Planck 2018)

With $H_0 = 67.36$ km s$^{-1}$ Mpc$^{-1}$, $\Omega_m = 0.3153$, $\Omega_\Lambda = 0.6847$:

- **Hubble radius ($c/H_0$):** $14.52$ Gly
- **Particle horizon today:** $47.02$ Gly
- **Cosmic event horizon today:** $16.69$ Gly (asymptotic de Sitter horizon: $17.54$ Gly)

| Probe Speed ($\beta = v/c$) | Max Comoving Reach (Gly) | Fraction of Event Horizon Volume | Fraction of Observable Universe Volume |
| ---: | ---: | ---: | ---: |
| 0.01 | 0.167 | $1.00 \times 10^{-6}$ | $4.47 \times 10^{-8}$ |
| 0.10 | 1.669 | $1.00 \times 10^{-3}$ | $4.47 \times 10^{-5}$ |
| 0.20 | 3.338 | $8.00 \times 10^{-3}$ | $3.58 \times 10^{-4}$ |
| 0.50 | 8.346 | $1.25 \times 10^{-1}$ | $5.59 \times 10^{-3}$ |
| 0.90 | 15.022 | $7.29 \times 10^{-1}$ | $3.26 \times 10^{-2}$ |
| 0.99 | 16.524 | $9.70 \times 10^{-1}$ | $4.34 \times 10^{-2}$ |
| 1.00 | 16.691 | $1.000$ | $4.47 \times 10^{-2}$ |

Only the gravitationally bound **Local Group** remains permanently retained; galaxies beyond it are reachable at most one-way before crossing the event horizon. Evolving dark energy ($w(z) \ne -1$) alters this asymptotic horizon and makes maximal expansion a testable cosmological hypothesis.

## Formal Verification Scope

`Formalization/StellarAestivationInvariants.lean` proves discrete/order-theoretic invariants of the analytical relations in pure Lean 4.37.1 (zero Mathlib, zero `sorry`, zero custom axioms). Formal verification certifies internal mathematical consistency rather than empirical validity.

## Limitations

- All values are upper bounds from idealized physics. Losses in lifting, conversion, storage and transport are left out, so achievable values would be lower by an unknown margin.
- The catalogue holds 24 nearby objects, and the Milky Way and Local Group budgets are scaled from it and not summed over surveyed stars.
- The horizons assume flat $\Lambda$CDM with Planck 2018 parameters. Evolving dark energy would change them.
- The gain from waiting for a colder universe is disputed. This paper computes the bound and does not settle that dispute.

## Conclusion

Four limits were computed with one set of constants. Removing $0.92\,M_\odot$ from the Sun raises the usable fusion budget, but that budget stays near 0.7% of the rest-mass energy that is often quoted. Landauer's bound permits far more bit erasures in a colder universe, while the value of waiting depends on assumptions that remain contested. No probe launched today can pass the event horizon at about 16.7\,Gly. The next step is to replace the idealized efficiencies with component-level estimates and to repeat the horizon calculation with evolving dark energy.

## AI-Assistance Disclosure

AI assistance was used during the drafting of manuscript text, structuring of Python calculations and tests, verification of bibliography metadata, and generation of pure Lean 4 invariant proofs. All calculations, unit tests, Lean 4 proofs, and LaTeX builds were executed and verified directly.

In the revision of 26 December 2026, Claude (Anthropic) was used to check the bibliographic records against Crossref, to compile the Lean file (Lean 4.37.1, exit code 0), and to draft the added source notes, keywords, limitations and conclusion.
