# Clean House ledger — RiemannHypothesisProof

One line per claim: where, outcome, evidence, date. Outcomes: HOLDS · HOLDS-WITH-CHANGE · DEFINITIONAL (true by construction, not a finding) · FAILS · UNRUNNABLE · NO-MACHINERY · OPEN.
Rule for this file: the claim is recomputed WITHOUT calling the code that states it (mpmath, numpy and a sieve written for the check); what a false claim would have returned is written first.

## 2026-12-10 · unit: the Ω / d* record (`rhp/omega_dstar.py`, docs `omega_dstar_2026-11-11`, `gap_side_2026-11-12`, `ceiling_descent_rerun_2026-11-12`, `four_dstar_2026-11-12`)

Baseline before the pass: 158 passed, 3 skipped. Recomputation: `experiments/clean_house_omega_dstar.py` → `clean_house_omega_dstar.json` (16 claims; no FAILS); test `tests/test_clean_house_omega_dstar.py`. Provenance (author, 2026-12-10): the four d* values and d*_RG came out of claude.ai conversations, not from the literature; the Ω result is the 2026-04-09 run. Rule 6: every item below that rests on a claude.ai-era statement is tagged `Oops:` in its page.

| id | claim | outcome | evidence |
|---|---|---|---|
| H1 | Ω = W(1) = 0.567143290409783873 by four routes | HOLDS | largest disagreement 2.8e-52 |
| H2 | d* = −log₁₀Ω = Ω/ln 10 = 0.246307201473422578; d*·ln 10 = Ω | DEFINITIONAL | a change of base; wiki 17 already says "zero gap by construction" |
| H3 | T* = Ω·T_Planck = 8.0352e31 K (the paper's 8.0349e31 is a slip) | HOLDS | 8.0352e31; paper off by 3.5e-5 |
| H4 | the Boltzmann step e^{−T_P/T} gives x = e^{−1/x}, no positive root | HOLDS | x − e^{−1/x} > 0 on [1e-4, 1e4]; x ln x ≥ −1/e |
| H5 | gap side: x* = e^Ω = 1/Ω; ln x* = Ω = 1/x*; D* = d* | HOLDS | exact algebra; residuals below 1e-48 |
| H6a | decade table to 2e8 (counts, mean gaps) | HOLDS | own sieve; counts and means equal the stored table exactly |
| H6b | "the mean gap follows ln x (+0.4)" | HOLDS-WITH-CHANGE | the +0.4 is the comparison point (geometric middle), not a property of the primes; (b−a)/(li b − li a) reproduces the mean gap to 0.7 % (m = 3), 0.24 %, 0.13 %, 0.03 %, 0.01 % (m = 7) |
| H6c | composites per gap = mean gap − 1; digit weight per gap = (gap − 1)(m + 1) | DEFINITIONAL | every composite in a decade window has m + 1 digits |
| H6d | "gap entropy grows like ln ln x" | HOLDS-WITH-CHANGE | H − ln(mean gap) goes from −0.22 (m = 1) to +0.19 (m = 7) and is still rising: a trend, not a law |
| H7 | λ family: x*(λ) = W(λ)/λ, flip at W = 1, fold at W = −1 | HOLDS | table recomputed |
| H7b | d*/log₁₀e = Ω | DEFINITIONAL | change of base |
| H8 | N-shape closes at E = 2Ω | HOLDS | residuals below 1e-48; the same equation x = e^{−x} with x = E/2 |
| H9 | ceiling descent gains d* digits per step | HOLDS | 0.246307201473 measured over the last 10 steps; 4.06 steps per digit |
| H10 | 140e15 °F = 7.78e16 K; 1.4e17 K drops the conversion | HOLDS | 7.7778e16 K |
| H11 | f′(Ω) = −Ω, (f⁻¹)′(Ω) = −1/Ω, product 1 | HOLDS | recomputed |
| H12 | "J_N : x → 1/x sends the entropy crossing to the gap crossing" | HOLDS-WITH-CHANGE | the reciprocal is only the radial part of J_N; J_N itself is (r, θ) → (1/r, θ + π/2), order 4, no fixed point (ACA-006). Name it the reciprocal map |
| H13 | the 255-curve scan: 38 hits at d*, 0 at 0.24600, null mean 0.011 | HOLDS (reproduced) + DEFINITIONAL | rerun identical (255 curves, 32,385 pairs, 25,257 crossings, 38 / 0 / 19 hits). The 38 are scaled copies of ONE equation, x ln x = 1 (4 distinct curve pairs); they are not 38 independent coincidences. The scan was a discovery tool, not evidence |
| H14 | "the step S_f = e^{−x} is asserted in the paper, not derived" | OPEN (stated honestly in the docs) | no derivation exists; the crossing is exact given the step |
| H15 | the inertia half (version B, α line from c) | UNRUNNABLE | in no file; the original Gemini session is unrecovered (docs/ceiling_descent_rerun) |
| H16 | d*_RG as the fixed point of a Cayley–Dickson renormalization group | NO-MACHINERY | no literature source found; the v0 engine (`FourthAgePapers/DStarRG`) is inert in d*_taut and contracts to the trivial fixed point; the exact dimensional result is a rate (core fraction 8/d halves per doubling). See Ainulindale wiki 135 X-89 |
| H17 | "Gemini visualization of entropic digit growth failed with one d*" | UNRUNNABLE | the widget code was not saved; rebuilt as `visualizations/javascript/canvas2d_digit_growth.html` (63 browser-against-data comparisons) |

Watchdog (ACA, Prime Directive #5): no claim above had its answer supplied to the computation that produced it; d* = Ω/ln 10 is an identity of the definition and is labelled so. The page and the data baker are new code written in this pass; the self-check of the page compares the browser with the baked mpmath/sieve data, not with the page's own formulas.

## 2026-12-18 · unit: the whole repository (the Ω / d* record was done 2026-12-10)

Baseline before the pass: **163 passed, 3 skipped** (2 min 31 s). After: **174 passed, 0 skipped** (2 min 41 s). Standing rule applied (Cody, 2026-12-18): `:CALCULATED` stays only where code has calculated that result; a label with no code behind it is given code or loses the label.
Notebooks 01–06 re-executed clean (`nbconvert --execute`, output to the scratchpad, 0 errors); the nine SVG figures they regenerate (`figures/` 4, `rhp/atlas_riemann_fermat/` 5) are identical to the committed ones after masking matplotlib's per-run ids and dates, so nothing was re-committed.

| id | claim | outcome | evidence |
|---|---|---|---|
| C1 | 3 test skips ("ValaQuenta not found") | ANOMALY chased, FIXED | ValaQuenta was restructured to `engines/<category>/<engine>/`; `rhp/zerorb.py` looked only in the old `modules/` (now empty folders), so three 0_RB tests had skipped silently since the restructure. The loader now tries the new layout, then the old, and imports through the package (h_rb_hat uses relative imports). The 3 tests run and pass |
| C2 | paper §3.1: π^(−s/2) is the factor that centres the reflection; table of four residuals | HOLDS | `experiments/half_is_the_equator.py` T1 reproduces the paper's table digit for digit; new independent test `tests/test_paper_s3_s5.py::test_s31…` (also asserts the π-free pair is far from 0). The script was only in the ContextPlease scratchpad: copied into `experiments/` (original untouched) |
| C3 | §3.2: θ = πσ is an exact change of variable | DEFINITIONAL | bookkeeping, as the paper states ("not evidence about zeros"); table reproduced by T2 |
| C4 | §4.2, §4.6 (T1, T3) | HOLDS | T1 as C2; T3: |x^ρ| = x^σ, arithmetic, script reproduced |
| C5 | §4.4 / §5.1 amplitude Lagrangian: J = 0 ⇔ σ = ½, ∂²L/∂σ² > 0, J_fwd × \|J_bwd\| = e^(−E) | HOLDS | archived `noether_derivation.py` rerun: all checks pass; independent test `test_s51…`. The archived script prints "Gap status: CLOSED … DERIVED, not asserted": a status line above the evidence (ACA T9). The archive is frozen; the paper's own "Stated limit" (L is symmetric by construction, AM–GM) is the correct statement and stands |
| C6 | §4.5 in-phase/quadrature balance, labelled `:CALCULATED`, evidence "follows from 4.4" | HOLDS-WITH-CHANGE | the label had no code of its own. Now computed: `test_row45…` (Q/I = e^((2σ−1)E), = 1 at ½, arctan 1 = π/4, and ≠ 1 off the line) |
| C7 | §4.8 θ(γₙ)/π − (n−1) fluctuates about −½ | HOLDS | first 100 zeros, 30 digits: mean −0.4999, sd 0.218, range −0.998 … −0.044; `test_row48…` (criterion fixed first: mean of 60 within 0.1 of −½) |
| C8 | §7.2 hub direction arg(iζ′) ≡ −θ(γₙ) mod π, n = 1…10, to 1e-6 | HOLDS | measured 3e-30; `test_s72…` |
| C9 | §7.3 dφ/dt = −θ′(t), θ′ = ½Reψ(¼+it/2) − ½ln π; θ′ changes sign at 6.30 | HOLDS-WITH-CHANGE | formula matches numerical d/dt of θ to 1e-31 at six t; the root of θ′ is **6.2898**, the paper's 6.30 is a grid reading (wording note, not edited); `test_s73…` |
| C10 | §7.4 Gram points g₀…g₅ = 17.846 … 38.999, Im ζ ≤ 5e-15 | HOLDS | θ(gₖ) = kπ solved at 30 digits; Im ζ ~ 1e-30; `test_s74…` |
| C11 | §13 (state, 2026-11-21): 149 tests, ledger 14/14, Ω 2.5e-39, Weil 4e-13, Klein 1.3e-31 | HOLDS-WITH-CHANGE | `python -m rhp.ledger`: 14/14, 2.50e-39, 4.55e-13, 1.25e-31. Tests are now 174 (dated line added to §13; the 2026-11-21 figures are kept as written) |
| C12 | §7.6, 7.9–7.12, 7.15, the 21 and 45 sample counts, §4.3, §11 zipper items | RERUN-CLEAN, numbers not compared | the code behind them exists in `rhp/` and notebooks 02–04 (executed clean) and the suite passes; the numbers quoted in the prose were not individually compared with the output this pass. The labels are supported by code; the comparison is open work |
| C13 | paper "References (to be verified by title page)" | OPEN | Crossref confirms the existence of Lagarias, Acta Arith. 89 (1999) 217–234 (doi:10.4064/aa-89-3-217-234, correction Acta Arith. 116 (2005) 293–294); Corless et al., Adv. Comput. Math. 5 (1996) 329–359 (doi:10.1007/bf02124750); Agrawal–Kayal–Saxena, Ann. Math. 160 (2004) 781–793; Bach, Math. Comp. 55 (1990) 355–380. Existence only: no statement was read in the papers. The fixed-base-set-to-2⁶⁴ pointer (LOG 2026-11-07 item 30) stays "from memory, unchecked". Annotated in `PAPER.md` §7.7 and the log line, not rewritten |
| C14 | `aca_lint.py` over `rhp/`, `experiments/`, `docs/`, `paper/`, `tests/`, README | 6 findings | **1 real**: `tests/test_extinction_nodal_zerorb.py` compared the count `spf == gpf` with itself (T2, could never fail): now compared with an independent prime-power count. 2 false positives (L4): `boundary_engine.py:248` is a determinism check (the same call twice; weak but not a tautology), `uns_map.py:69` is the `x == x` NaN test. 2 L1 hits are honest "recalled/from memory, to be verified" labels (C13) |
| C15 | CI: JOSS gate failed (no `.github/workflows`) | FIXED, unverified until pushed | `.github/workflows/tests.yml` (pytest with ValaQuenta checked out, `-rs` so skips are printed). `joss_check.py`: OK. The workflow has not run on GitHub |
| C16 | the site gallery page `michaelrendier.github.io/gallery/RiemannHypothesisProof.html` (new 2026-12-18) | caught in process | my first self-check assumed the gaps of a decade sum to exactly 9·10^m; they sum to it up to a whole-number boundary offset (0, 8, −2, −4, 0, 16, −12 for m = 1…7). The page's check now tests that. H6b figures re-derived with mpmath: relative errors −12.36 %, −3.89 %, −0.68 %, −0.24 %, −0.13 %, −0.04 %, −0.01 % (the 2026-12-10 row for m = 6 says 0.03 %: rounding, the value is 0.0365 %) |
| C17 | my own first draft of `tests/test_paper_s3_s5.py` | caught in process | failed in the full suite, passed alone: other test modules lower the global mpmath precision; precision is now scoped per test (`at30`) |

Watchdog (ACA): none of C2–C10 had its answer supplied to the computation: the tables are recomputed with mpmath from definitions, the new tests recompute them without calling the scripts they check, and each asserts what a FALSE claim would return (the π-free pair far from 0; the current non-zero off ½; Q/I ≠ 1 off the line). The request that started this pass did not name an expected answer (T10: no).

