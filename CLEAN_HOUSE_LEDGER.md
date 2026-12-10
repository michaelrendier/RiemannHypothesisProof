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
