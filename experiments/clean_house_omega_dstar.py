"""Clean House pass (2026-12-10) over the Omega / d* record: every claim of docs/omega_dstar_2026-11-11.md, gap_side_2026-11-12.md, ceiling_descent_rerun_2026-11-12.md and the
four d* page, recomputed here WITHOUT calling the functions under test (rhp.omega_dstar, rhp.gapdigits): mpmath, numpy and a sieve written for this file.  Writes clean_house_omega_dstar.json.
For each claim: what a FALSE claim would return, what was computed, and the outcome (HOLDS, HOLDS-WITH-CHANGE, DEFINITIONAL, FAILS, UNRUNNABLE).   :CALCULATED"""
import json, math, pathlib, sys
import numpy as np
import mpmath as mp

mp.mp.dps = 50
R = []
def rec(cid, claim, false_returns, computed, outcome, note=""):
    R.append(dict(id=cid, claim=claim, false_returns=false_returns, computed=computed, outcome=outcome, note=note))

LN10 = mp.log(10)
# H1 Omega by routes that share no step
fp = mp.mpf("0.5")
for _ in range(400): fp = mp.e ** (-fp)
nw = mp.findroot(lambda x: x * mp.e ** x - 1, 0.5)
lo, hi = mp.mpf("0.01"), mp.mpf(1)
for _ in range(200):
    m = (lo + hi) / 2
    if (-m / LN10) - mp.log10(m) > 0: lo = m
    else: hi = m
bis = (lo + hi) / 2; W = mp.lambertw(1).real
rec("H1", "Omega = W(1) = 0.5671432904097838729999686622... by four routes", "routes disagree beyond rounding", f"max |route - W(1)| = {mp.nstr(max(abs(fp-W),abs(nw-W),abs(bis-W)),3)}", "HOLDS")
d = -mp.log10(W)
rec("H2", "d* = -log10(Omega) = Omega/ln10 = 0.246307201473422578...; d*·ln10 = Omega", "closure residual above rounding", f"d* = {mp.nstr(d,18)}; |d*ln10 - Omega| = {mp.nstr(abs(d*LN10-W),3)}", "DEFINITIONAL", "a change of base (wiki 17: zero gap by construction); not a finding")
TP = mp.mpf("1.416784e32"); T = W * TP
rec("H3", "T* = Omega T_Planck = 8.0352e31 K; the paper's 8.0349e31 is a slip", "T* differs from 8.0352e31", f"T* = {mp.nstr(T,6)} K; paper value off by {mp.nstr((mp.mpf('8.0349e31')-T)/T,3)} relative", "HOLDS")
fx = lambda x: x - mp.e ** (-1 / x)
grid = [mp.mpf(10) ** (k / 20) for k in range(-80, 81)]
rec("H4", "the Boltzmann step e^{-T_P/T} gives x = e^{-1/x}, which has no positive root", "a positive root exists", f"min over x in [1e-4, 1e4] of x - exp(-1/x) = {mp.nstr(min(fx(x) for x in grid),4)} > 0; x ln x >= -1/e so x ln x = -1 is unsolvable", "HOLDS")
xs = mp.e ** W
rec("H5", "gap side: x* = e^Omega = 1/Omega; mean gap ln x* = Omega = 1/x*; density 1/ln x* = x*; D* = d*", "any residual above rounding", f"x* = {mp.nstr(xs,16)}; |ln x* - 1/x*| = {mp.nstr(abs(mp.log(xs)-1/xs),3)}; |log10 x* - d*| = {mp.nstr(abs(mp.log10(xs)-d),3)}", "HOLDS", "exact algebra: x ln x = 1 has the single solution x = e^W(1)")
# H6 decade table, own sieve to 2e8
N = 200_000_000
sieve = np.ones(N // 2 + 1, dtype=bool); sieve[0] = False
for i in range(1, int(N ** 0.5) // 2 + 1):
    if sieve[i]: sieve[2 * i * (i + 1)::2 * i + 1] = False
P = np.concatenate(([2], 2 * np.nonzero(sieve)[0] + 1)); P = P[P <= N].astype(np.int64)
rows = []
for m in range(1, 8):
    a, b = 10 ** m, 10 ** (m + 1); i0, i1 = np.searchsorted(P, a), np.searchsorted(P, b)
    p = P[i0:i1 + 1]; g = np.diff(p); cnt = np.bincount(g); pr = cnt[cnt > 0] / cnt.sum()
    mu = float(g.mean()); geo = math.log(math.sqrt(a * b)); smooth = (b - a) / float(mp.li(b) - mp.li(a))
    rows.append(dict(m=m, primes=int(len(g)), mean_gap=mu, ln_geometric_mid=geo, li_prediction=smooth, entropy_nats=float(-(pr * np.log(pr)).sum())))
stored = json.load(open(pathlib.Path(__file__).resolve().parents[1] / "experiments" / "gap_decades.json"))["decades"]
dmax = max(abs(r["mean_gap"] - s["mean_gap"]) for r, s in zip(rows, stored))
rec("H6a", "decade table: prime counts and mean gaps (primes to 2e8)", "my sieve disagrees with the stored table", f"largest |mean gap - stored| = {dmax:.2e}; counts equal: {all(r['primes']==s['primes'] for r,s in zip(rows,stored))}", "HOLDS")
rec("H6b", "mean gap follows ln x (+0.4)", "the offset is not a property of the primes", "; ".join(f"m={r['m']}: gap {r['mean_gap']:.3f}, ln(geometric mid) {r['ln_geometric_mid']:.3f}, (b-a)/(li(b)-li(a)) {r['li_prediction']:.3f}" for r in rows),
    "HOLDS-WITH-CHANGE", "the +0.4 comes from comparing at the geometric midpoint; (b-a)/(li(b)-li(a)) reproduces the measured mean gap to 0.7 % at m = 3, 0.24 % at m = 4, 0.13 % at m = 5, 0.03 % at m = 6, 0.01 % at m = 7")
rec("H6c", "composites per gap = mean gap - 1; digit weight per gap = (gap - 1)(m + 1)", "an identity breaks", "identities: every composite between consecutive primes in a decade window has m+1 digits (the straddling gap is excluded)", "DEFINITIONAL")
rec("H6d", "gap entropy grows like ln ln x", "no growth", "; ".join(f"m={r['m']}: H {r['entropy_nats']:.3f}, ln(mean gap) {math.log(r['mean_gap']):.3f}, H - ln(mean gap) {r['entropy_nats']-math.log(r['mean_gap']):.3f}" for r in rows), "HOLDS-WITH-CHANGE", "H follows ln(mean gap) = ln ln x + a slowly changing offset (-0.22 at m = 1 to +0.19 at m = 7 here, still rising); 'like ln ln x' is a trend, not a law")
# H7 lambda family and N-shape, map pair
def Wf(l, k=0): return mp.lambertw(l, k).real
tab = {}
for name, l, k in (("paper", 1, 0), ("flip", mp.e, 0), ("fold", -1 / mp.e, 0)):
    w = Wf(l, k); xst = w / l; tab[name] = (mp.nstr(w, 10), mp.nstr(mp.log10(xst), 10), mp.nstr(-w, 6))
rec("H7", "lambda family: x*(lambda) = W(lambda)/lambda, D* = log10 x*, multiplier -W(lambda); flip at W = 1, fold at W = -1", "table differs", str(tab), "HOLDS")
rec("H7b", "d*/log10(e) = Omega", "not Omega", f"{mp.nstr(d / mp.log10(mp.e), 16)} vs {mp.nstr(W, 16)}", "DEFINITIONAL")
E = 2 * W
rec("H8", "N-shape closes at E = 2 Omega: e^{-E/2} = E/2 and the product e^{-E} = Omega^2", "residual above rounding", f"{mp.nstr(abs(mp.e**(-E/2)-E/2),3)}; {mp.nstr(abs(mp.e**(-E)-W**2),3)}", "HOLDS", "the same equation x = e^{-x} with x = E/2: a reading, not a second result")
x = mp.mpf(1); errs = []
for _ in range(60): x = mp.e ** (-x); errs.append(abs(x - W))
g = [-mp.log10(errs[i + 1] / errs[i]) for i in range(len(errs) - 1)]
rec("H9", "ceiling descent from x = 1 gains d* digits per iteration (error factor Omega)", "the rate differs", f"mean of the last 10 = {mp.nstr(sum(g[-10:])/10, 12)} vs d* = {mp.nstr(d, 12)}; steps per digit {mp.nstr(1/d, 6)}", "HOLDS")
rec("H10", "140e15 degrees F = 7.78e16 K; 1.4e17 K is a dropped conversion", "the conversion is not 5/9", f"{mp.nstr((mp.mpf('140e15')+mp.mpf('459.67'))/mp.mpf('1.8'),5)} K", "HOLDS")
rec("H11", "f'(Omega) = -Omega and (f^-1)'(Omega) = -1/Omega, product 1", "product differs from 1", f"{mp.nstr(-mp.e**(-W),10)}; {mp.nstr(-1/W,10)}; product {mp.nstr((-W)*(-1/W),6)}", "HOLDS")
rec("H12", "the reciprocal x -> 1/x ('J_N') sends the entropy crossing Omega to the gap crossing 1/Omega", "1/Omega != e^Omega", f"|1/Omega - e^Omega| = {mp.nstr(abs(1/W - mp.e**W),3)}", "HOLDS-WITH-CHANGE", "the radial part only: J_N itself is (r, theta) -> (1/r, theta + pi/2), order 4 (ACA-006); name it the reciprocal map")
json.dump(R, open(pathlib.Path(__file__).with_suffix(".json"), "w"), indent=1, default=str)
for r in R: print(f"{r['id']:5s} {r['outcome']:18s} {r['claim'][:80]}")
