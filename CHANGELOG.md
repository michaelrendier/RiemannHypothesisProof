# Changelog

Generated from the git history of RiemannHypothesisProof by `tools/joss_check.py --scaffold` on 2026-12-17; every entry is a commit's date and first line. There are no tagged releases yet: everything below is unreleased.


## 2026-12

- 2026-12-18 Clean House over the whole repository: stale ValaQuenta path made three tests skip silently (fixed; 174 pass, 0 skip); tautological assert replaced; paper §3, §4.4–4.5, §4.8, §5.1, §7.2–7.4 recomputed by new tests; CI workflow; six notebooks re-executed clean; references checked against Crossref (existence); site gallery page.
- 2026-12-10 Clean House over the Omega / d* record (16 claims recomputed, ledger, Oops tags) and the rebuilt digit-growth picture (Canvas 2D, 63 browser-against-data compar
- 2026-12-02 Merge remote-tracking branch 'origin/main'
- 2026-12-02 gallery lightbox: image double-offset (flex centring + translate) pushed it off-centre and under the info panel; anchor at left:0;top:0
- 2026-12-02 galleries: navigation contract; visualizations in the standard style (vq.css, page.js, contact bar, header, footer); lightbox centred and zoomed about the displ

## 2026-11

- 2026-11-30 Visualizations gallery pages and the extinction-flow player in the standard gallery style (header with back links, contact bar, footer, theme toggle); flow_play
- 2026-11-30 Gallery rebuilt with the shared template: navigation back to the repository page and all galleries
- 2026-11-30 Follow the ValaQuenta restructure: engines/<category>/<engine>, working/engines_pending (tools/propagate_layout.py); 18 files
- 2026-11-28 ACA-001: the retracted 'Yang-Mills mass gap / BAO spectral residue' wording replaced (originals in ContextPlease/INFRACTIONS.md), retraction banners, standard w
- 2026-11-28 requirements: drop the stray 'ok' (a pytest fork installed 2026-09-28 by the old pip-hook parser; it shadowed the real pytest)
- 2026-11-26 INSTALL.md: system-software block (every non-Python program the code calls); requirements.txt caught up with the root environment
- 2026-11-26 INSTALL.md (the .venv install, ValaQuenta editable)
- 2026-11-26 Gallery: header links to the live zeta pathway + Aizawa viewer and the JS visualizations; paper 3.3 J_N corrected (order 4, unit circle invariant, quarter turn)
- 2026-11-25 docs: four-faces d* block (propagated from ValaQuenta h_rb_hat)
- 2026-11-25 Gallery: per-image headers (play, step, slider; own controls); everything paused by default; draw on demand instead of a continuous render loop
- 2026-11-25 Gallery: image badges black on gold for contrast
- 2026-11-25 Gallery: every image panel carries an index badge (Image 1-11)
- 2026-11-25 Gallery: number the 250 steps on the zeta panel (end of each 100-zero block; every 10th by default, every step optional)
- 2026-11-25 Two orthogonal parts (zeros vs smooth theta'/pi) and the Mobius-band reading of the path
- 2026-11-24 Curvature, Mach number, speed ceilings; zeros as a vortex sheet (zeta'/zeta residue 1); Mach lines on the rate-plane panels
- 2026-11-24 Gallery pass 7: the hat (zeros' pair correlation against the sine-kernel hat; Aizawa z-well against the quartic and sine-kernel hats) and lobes as circles throu
- 2026-11-24 Gallery pass 6: exact asinh rate (the tanh encoding had clipped 83% of the zeta section), wide portrait and section views with the hyperbola bounds |Z'| = 30.9 
- 2026-11-24 Gallery pass 5: the Aizawa attractor in UNS (log-polar torus chart, colour by radial rate, z = b balance plane in place of the x = 1/2 frame), UNS phase-portrai
- 2026-11-24 Gallery pass 4: through-the-sphere chart (zeta compressed + driver Z'/Z), frontier curve (the orange slice), nested-slice measurements; favicon on the page and 
- 2026-11-24 Gallery pass 3: orientation gizmo in each 3-D frame, critical line in every frame's coordinates (x = 1/2 frame, curve, tags, sigma neighbours), attractor painte
- 2026-11-24 Gallery: zeta pathway drawn as lines, block-by-block view with slider (each 100 zeros separately), flow map of the blocks, prime-flow panel (Landau) replacing t
- 2026-11-24 Gallery: the zeta pathway as a 250-step animation (100 zeros per step, 1 step per second) beside Aizawa; prime spring and zero spectrum follow the step; pole-vi
- 2026-11-24 RHP: JavaScript visualizations sub-gallery (webgl_aizawa_vs_zeta_uns: Aizawa vs the zeta pathway in UNS, 25,000 zeros), core-maths note, diagonal-quadratics exp
- 2026-11-24 rhp: strange_path records the found source (Holographic Aizawa Attractor) and its CONFIG; poles_view figure (Aizawa and zeta from the pole)
- 2026-11-24 rhp: trig_hexagon (A2 log-space, symmetry invariances, trig from the rotation group) and strange_path (port of the JS generateGeometry/rk4Step, Aizawa orbit, ze
- 2026-11-21 Galleries: contact header and footer (email, Facebook, ORCID) on every page; .nojekyll for GitHub Pages
- 2026-11-21 Image galleries: thumbnail/brightness option, #g= group deep links
- 2026-11-21 Image gallery: interactive gallery page of every generated image, with grouping, descriptions and provenance
- 2026-11-21 Paper draft 0.2: state of the repository (149 tests pass; scipy and sympy added to the venv), intended code for pathways P1-P5, the 2026-11-20 claim noted as un
- 2026-11-16 PLAN TODO and paper stub: The Zipper
- 2026-11-16 Add NOTEBOOK_CATALOG.ipynb: every notebook with kernel and synopsis
- 2026-11-12 Step 3 Chebyshev bias from L(chi_-4) zeros; engine-pause primer with all findings
- 2026-11-12 Step 2: Fermat cubic zero-phase scan from a_p vs AFE zeros; tests; doc
- 2026-11-12 Fix: restore rhp/flow.py (notebook 02) overwritten in log 51; my module is rhp/factor_flow.py; full suite 146 passed (log 58)
- 2026-11-12 Gaps step 1: ToneBank/FermatBank, GF(p^k) counts, Guinand-Weil two-sided identity, executable ledger (14/14) (log 57)
- 2026-11-12 Four d* documentation read against RHP: d*, d*_taut, d*_ln10 matched to digit length, digits per step, digit-to-gap Jacobian; one crossing two coordinates (log 
- 2026-11-12 Glossary: which number is which (Omega_zeta-Sigma, d*, A_fermat original vs later, prime-spacing crossing); open item on the two descriptions of A_fermat
- 2026-11-12 Correct two numbers in the ln10 note (rotation mod 2pi 1.130 rad; base 10.0288)
- 2026-11-12 Record Cody's account of the ln10 / four-d* origin; what is verified about ln10 (log 55)
- 2026-11-12 Omega setup provenance (turns 51-57): ln10 cancels, lambda = ab = 1 carries the result, S = ln X and x = 1/X read as the prime-spacing crossing (log 54)
- 2026-11-12 Original Omega derivation recovered and reproduced: forward T=T_P e^-S, inverse S=x; the 3.05e-16 is brentq vs lambertw; A_fermat originally the d=0 endpoint (l
- 2026-11-12 claude.ai conversation of 2026-04-09 read: earliest Omega record, Hagedorn (prime digit ceiling) vs Planck (arithmetic horizon), inverse-Planck twin (log 52)
- 2026-11-12 Flow of the factors: Laplacian sources, primes scattered vs zeros rigid, Fermat finite-tone wave (multiple zeros, polynomial inverse growth); glossary symbol di
- 2026-11-12 Nodal extraction with both sides mapped: psi/M node locking to 1e7; xi and 1/xi share nodal lines; rungs cross the critical line at right angles (log 50)
- 2026-11-12 Three Gemini conversations read; Hamiltonian Convergence widget decoded (Vogel spiral, step alpha^-1 in degrees, arms = continued fraction); log 49
- 2026-11-12 Fermat side as prime spacing: gap data, scan, x ln x = 1 at d*, inversion pairing, d* digits per step from the ceiling (log 48)
- 2026-11-12 Historic sources searched (Drive, Ptol, SD card); saved Gemini chat found; natural-term crossing scan: one equation u e^u = 1 describes d* and Omega (log 47)
- 2026-11-12 Gemini primer read; Gemini code searched; Omega = e^pi naming collision and the two thermal scales recorded (log 46)
- 2026-11-12 Ceiling-descent experiment rebuilt from claude.ai primer: polar field port, K on three surfaces, 140Q F = 7.78e16 K (log 45)
- 2026-11-12 Fermat side of the horizon: Jacobi-sum tones, exceptional primes certified to the Weil threshold n=2..20; inertia-chase record read (log 44)
- 2026-11-12 The three Lambert values located in the experiment: coupling family x* = W(lambda)/lambda, flip at e, fold at -1/e, d*/log10 e = Omega; bulb tangent points (log
- 2026-11-11 Exponential-family cardioid (UFformulary lkm cardioid-julia) carries the Lambert values: exp_cardioid, test, doc, log 42
- 2026-11-11 omega_dstar test: fold value is good to sqrt(eps), not eps (branch-point singularity); fixes the failing test in d2f9546
- 2026-11-11 Omega and d* reproduced from the First Age experiment: four routes, blind crossing, map pair, N-shape closure (rhp/omega_dstar.py, doc, test, log 41)
- 2026-11-11 Mertens wave from the 25,000 zeros; zero-phase windings vs Archimedean (Ulam/polygonal); zeta'(rho) table; image catalog builder renders atlas entries (log 39, 
- 2026-11-11 Beurling systems and the non-UFD level: gated primes break the PNT as predicted, random primes ten times rougher, Z[√-5] irreducibles denser than ideals (rhp/be
- 2026-11-11 J₂ definition tested: four-cycle operator, Klein group, Galois involution, slot rules vs the e₄ axis (rhp/j2.py, probe, doc, test, log 37)
- 2026-11-11 Norm check at the Cayley–Dickson tower interfaces (rhp/normcheck.py, probe, doc, test, log 36)
- 2026-11-10 Zero-Divisor Tree rebuilt in RHP: counts T16-T256, descent rule, clean corridors k+4, immortality, survivors recursion; ZD incidence = slot-test deform graph; 1
- 2026-11-10 Bit flip: slot bits two ways (Euler criterion vs Jacobi) to 1e7; primes never rejected; 3 Carmichael survivors of all 7 bits; 127 tests
- 2026-11-10 The Shape: Omega-onion to 1e7, Fermat hyperbola and Euler circle exhaustive to 1e6, tower Z/Z[i]/Hurwitz/E8 (units 2/4/24/240, holes 100/50/0/0 percent); 126 te
- 2026-11-10 Fermat-side probe: L(s,chi_-4) zeros, zeta_Q(i) lines and Lambda_K doubling, Weil bound on Fermat curves, two-squares thinning
- 2026-11-10 Nodal-line extractor: marching squares, exact prime crossings, xi strip ladder (21 rungs, 20 Im lines at the heartbeat extrema, no off-line crossing); min prima
- 2026-11-10 Slot 0 empty: |v_K|=|zeta_K| exact iff no prime on slot 0; charx rule; wheel ladder in log
- 2026-11-10 Ping to n=200,000 with 3066 and 25,000 zero-tones: perfect to ~1e3 / ~1e4; stragglers do not look more prime-like; corrects fixed-threshold reading; tower ratch
- 2026-11-10 Sedenion slot-rule test (T_16..T_128): CD tables exact, |v_K| = |zeta_K| for any slot assignment, sequential rule not distinguished from random; stragglers = y-
- 2026-11-10 Zeros 25k in-house recreation: 32-digit table (0 failures), Backlund count exact at 500 heights, table good to 5e-14; wave and ping re-run with 25,000 tones
- 2026-11-09 u = ln p clock test: zeta loops uniform in u, log-spiral radius law, wobble 1/2 p^-1/2; worm shares only the carrier; boundary_uclock.svg; 118 tests
- 2026-11-09 Boundary Condition Engine: 19 Gemini patterns + zeta paths, 3 transition mappings, NES-viewport menu layer with key-driven selftest; worm turn-around law, zeta 
- 2026-11-09 Original event_horizon_sim: worm = phase modulation (Bessel), rosette = amplitude modulation; gemini_original.svg; 113 tests
- 2026-11-09 Name the atlas: rhp/atlas -> rhp/atlas_riemann_fermat (Riemann-Fermat Atlas); refs, README, catalog PDF updated; 111 tests
- 2026-11-09 Two Trees inside zeta (Dirichlet split + line spectra), Gemini sims transcribed, 25000-zero table located; 111 tests
- 2026-11-08 Docs: image catalog (md + PDF mirror of SpaceClaude), Riemann canonical maths, stragglers equation, n-ball test, primes as spectral lines; 108 tests
- 2026-11-08 Pathway of the first K primes: flat/3-axis/sphere SVGs to 10^6 primes, torus radius, survivors after 65 primes, zero-height precision; tests, docs, log
- 2026-11-08 Heartbeat waveform derived from the two sets: exact Telperion/Laurelin mirror, zero-tone expansion, wind statistics, factor-step vs wind
- 2026-11-08 65-wheel coil: exact primality test below 317² from the 65 primes ≤ 313 (Ramanujan-sum response), tests, log
- 2026-11-07 The Heartbeat: area budget of the explicit formula's standing wave (zero circles hold 2.31% of pi, Hadamard constant to 3e-8), mean power vs Parseval on exact p
- 2026-11-07 Check of the pasted standing-wave summation: J_N is order 4 with r=1 invariant not fixed, not a symmetry of xi; area-pi claim false; exact transverse growth ide
- 2026-11-07 UNS map (number-free artefact detectors), hemispheres as one oscillation (parities, flux, nodal rungs, off-line flux pocket, lobe angle), spirals (pancake coil,
- 2026-11-07 Divergence detector: off-line zero as a dilation among rotations (control on real psi, injection, detection limit, frequency scan); diverge.svg; notebook 05 sec
- 2026-11-07 Extinction flow (Buchstab/Dickman) and its Laplace-dual reciprocity, order of approach, six-face net, nodal ladder on both hemispheres, ζ in 0_RB tests (Screw, 
- 2026-11-05 Two books (sieve/un-sieve) as the two springs, twin constant from the circles, clock-wheel resonance at 2*pi*n^2; twins atlas figure; notebook 04 section 8; 5 t
- 2026-11-05 Equatorial construction: sphere (Cayley map, π-factored phase, two counter-rotating waves), wrap (twins on the sieve spring, wheel beats, grip of the Euler prod
- 2026-11-04 Notebook 03: theta-clock, Gram crossings, echo spectrum = explicit formula, operator harness, Lehmer margins, balance branches, PRIMEGAME; anomaly log
- 2026-11-04 Notebook 02: prime wheels, the two halves (AFE), the xi'/xi flow, argument-principle accounting, a 3065-zero pathway
- 2026-11-03 Add the flattening map: rhp/uns, flatten, render; notebook 01; tests; §7 rewritten
- 2026-11-03 README: introduction, contents, status (draft 0.1)
- 2026-11-03 Draft 0.1 of the rewritten paper (from code) and the build plan
- 2026-11-03 Archive the repository as of 2026-11-03 before the rewrite (moved unchanged)

## 2026-10

- 2026-10-21 TODO update
- 2026-10-14 README: licence statement now GNU GPL v3.0
- 2026-10-14 Add standard GNU GPL v3.0 LICENSE

## 2026-09

- 2026-09-25 Addendum: theta-function toroidal helix -- major loop (chirp) vs minor loop (prime resonance)

## 2026-08

- 2026-08-31 PAPER §2.4.6: the H=xp clock is built in (4:3), the mass gap is the first stroke
- 2026-08-31 PAPER §6.3.1 — The Cymatic Nodal Line: why Re(s)=1/2 is a node, from Maxwell
- 2026-08-31 Addendum: the un-sieve clocked by zeta — invariance (B.1) and the 15% zero-clock recovery (D.1)
- 2026-08-30 PAPER §2.4 fleshed out; the recursive un-sieve addendum
- 2026-08-28 Migrate context primers to ContextPlease/hist_prime; generational-lineage addendum; README/TODO
- 2026-08-16 PAPER §6.5: the cardioid is the threshold, not the curve; sigma valuation
- 2026-08-15 PAPER §14: the Hagedorn ceiling of the Riemann gas; §12.1 tension recorded
- 2026-08-04 PAPER: add 6.4 (primes as antinodes) and 12.5 (Lambert W gives both zero coordinates)

## 2026-07

- 2026-07-17 Checkpoint: bank pending work before multi-repo push

## 2026-06

- 2026-06-29 Close internal gap: derive Noether currents from Euler product Lagrangian
- 2026-06-29 Add Claude CS academic evaluation (v8) and rewrite README as formal paper
- 2026-06-28 v8: Fermat N-Shape Theorem [ESTABLISHED] — primes as Un-Extinctable Bulk
- 2026-06-28 2026-06-28: PAPER.md v7 — §10 Tangent Balance, §11 Fermat's Nightmare, §12 Languages; TODO.md created
- 2026-06-14 2026-06-14: D-CS draft paper added, PAPER.md updates
- 2026-06-01 Add semantic engine conclusion and RH outreach primer 2026-05-11
- 2026-06-01 Merge remote-tracking branch 'origin/main'
- 2026-06-01 Update RH proof: README Roko line, sigma valuation, reviewer critique, notebooks

## 2026-05

- 2026-05-12 2026-05-11: SEMANTIC_ENGINE_CONCLUSION.txt — R-F-N pipeline first full run, Odlyzko 215k zeros + WordNet 2025, sigma=0.5 confirmed on natural language, first po
- 2026-05-11 2026-05-11: RiemannHypothesisProof.txt + README.md — v6: §3.7 code-as-flow/eddy-currents (if=boundary eddy, while=sustained eddy, recursion=nested eddy, functio
- 2026-05-11 2026-05-11: RiemannHypothesisProof.txt + README.md — v5: geodesic-phase chain added to Cor 2.5; (π/2)/π = step/period = phase offset; one angular generator thre
- 2026-05-11 2026-05-11: RiemannHypothesisProof.txt + README.md — rename SMNNIP/SMIP → SMMNIP (Standard Model of Monad Information Propagation) throughout live files; archiv
- 2026-05-11 2026-05-11: RiemannHypothesisProof.txt + README.md — v4: Theorem 2.14 — H/4 step size derived from J_N first principles; H_NN↔h, ħ_NN↔ħ SM analogy; four indepen
- 2026-05-11 2026-05-11: Context primer — Wiles route, structural revision plan, C5, Appendix A
- 2026-05-11 2026-05-11: README.md — v3 update: §3.6 entropy/inertia tangency, three-route table, updated summary table and Part 3 heuristics
- 2026-05-11 2026-05-11: RiemannHypothesisProof.txt — v3: Add §3.6 Entropy/Inertia Tangency at d*, update C1 partial support, add Bekenstein/Lambert refs, update summary tab
- 2026-05-10 Add independent sigma valuation by Claude Sonnet 4.6
- 2026-05-10 Remove license: all rights reserved, no license granted
- 2026-05-10 Merge: add notebooks + requirements to README; add 8 proof notebooks
- 2026-05-10 Initial commit: RH proof structure, 8 notebooks, README, PAPER
- 2026-05-10 Move proof paragraph from Ainulindale README; add as lead section
- 2026-05-09 Update README for v2 proof structure and confidence stratification
- 2026-05-09 Restructure proof: four-part stratification (Established/Heuristic/Theoretical)
- 2026-05-09 Update RiemannHypothesisProof.txt
- 2026-05-09 Add Tesla spherical cavity resonance, Cymatics node line theorem, IEEE 519 — Step 5 fully supported
- 2026-05-09 Update README: cover image, anti-Möbius J_N, Wiles=T_trans, cardioid, resolved OPs
- 2026-05-09 Revise proof: J_N as anti-Möbius, Wiles=T_trans, cardioid geometry, OP-3 closed
- 2026-05-09 Add Riemann sphere visualization (cover image)
- 2026-05-09 2026-05-09: RiemannHypothesisProof.txt — Initial proof via elliptic curve inversion and Modularity Theorem
- 2026-05-08 2026-05-08: LICENSE_code — MIT License
- 2026-05-08 2026-05-08: LICENSE_paper — CC0 1.0 Universal
- 2026-05-08 2026-05-08: RH_proof_direction_2026-05-08.txt — Full 10-section working paper with confidence tiers
- 2026-05-08 2026-05-08: README.md — Initial commit; proof direction overview, coordinate transform, J_N identification, Berry-Keating candidate, CC0/MIT license
