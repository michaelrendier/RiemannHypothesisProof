"""Bakes visualizations/javascript/digit_growth_data.js for canvas2d_digit_growth.html: the Omega / d* quantities (mpmath, 50 digits), the decade table of the primes to 2e8 (own sieve: gap
histograms, mean gaps, entropy, the li prediction), and the digits-per-step of four iterations measured at 60 digits.   :CALCULATED   Run: .venv/bin/python experiments/build_digit_growth_data.py"""
import json, math, pathlib
import numpy as np
import mpmath as mp
mp.mp.dps = 60
OUT = pathlib.Path(__file__).resolve().parents[1] / "visualizations" / "javascript" / "digit_growth_data.js"
W = mp.lambertw(1).real; LN10 = mp.log(10); dstar = W / LN10; xstar = mp.e ** W
# primes to 2e8, own sieve
N = 200_000_000
sv = np.ones(N // 2 + 1, dtype=bool); sv[0] = False
for i in range(1, int(N ** 0.5) // 2 + 1):
    if sv[i]: sv[2 * i * (i + 1)::2 * i + 1] = False
P = np.concatenate(([2], 2 * np.nonzero(sv)[0] + 1)); P = P[P <= N].astype(np.int64)
dec = []
for m in range(1, 8):
    a, b = 10 ** m, 10 ** (m + 1); i0, i1 = np.searchsorted(P, a), np.searchsorted(P, b)
    g = np.diff(P[i0:i1 + 1]); cnt = np.bincount(g); pr = cnt[cnt > 0] / cnt.sum()
    gmax = 140; hist = [int(c) for c in cnt[:gmax + 1]] + [0] * max(0, gmax + 1 - len(cnt))
    dec.append(dict(m=m, primes=int(len(g)), mean_gap=float(g.mean()), entropy=float(-(pr * np.log(pr)).sum()), max_gap=int(g.max()), hist=hist[:gmax + 1], tail=int(cnt[gmax + 1:].sum()),
                    li_pred=float((b - a) / (mp.li(b) - mp.li(a))), ln_mid=math.log(math.sqrt(a * b))))
# four iterations measured at 60 digits: error of each step against its limit
def slope(errs, i0, i1): return float(-(mp.log10(errs[i1]) - mp.log10(errs[i0])) / (i1 - i0))
x = mp.mpf("0.5"); e1 = []
for _ in range(120): x = mp.e ** (-x); e1.append(abs(x - W))
phi = (1 + mp.sqrt(5)) / 2; z = mp.mpf(2); e2 = []
for _ in range(120): z = 1 + 1 / z; e2.append(abs(z - phi))
x = mp.mpf("0.5"); e3 = []
for _ in range(7): x = x - (x * mp.e ** x - 1) / ((x + 1) * mp.e ** x); e3.append(abs(x - W))
t = mp.mpf(1) / 5; s = mp.mpf(0); e4 = []; at = mp.atan(mp.mpf(1) / 5)
for k in range(40): s += (-1) ** k * t ** (2 * k + 1) / (2 * k + 1); e4.append(abs(s - at))
algos = [dict(name="x -> exp(-x)  (fixed point Omega)", per_step=slope(e1, 20, 100), theory=float(dstar), kind="linear, factor Omega per step"),
         dict(name="z -> 1 + 1/z  (fixed point phi)", per_step=slope(e2, 20, 100), theory=float(-mp.log10(1 / phi ** 2)), kind="linear, factor 1/phi^2 per step"),
         dict(name="Newton on x e^x - 1 (Omega)", per_step=None, theory=None, kind="quadratic: the digits roughly double each step", digits=[float(-mp.log10(e)) for e in e3 if e > 0]),
         dict(name="atan(1/5) series (Machin), per term", per_step=slope(e4, 5, 35) / 1.0, theory=float(mp.log10(25)), kind="linear, factor 1/25 per term (two terms of the series per factor)")]
# the series is in odd powers: each term multiplies by 1/25; slope per TERM
algos[3]["per_step"] = slope(e4, 5, 35)
data = dict(omega=mp.nstr(W, 50), d_star=mp.nstr(dstar, 40), x_star=mp.nstr(xstar, 40), decades=dec, algos=algos, err_exp=[float(mp.log10(e)) for e in e1[:60]],
            decade_rows=len(dec), sieve_limit=N)
OUT.write_text("// Baked by experiments/build_digit_growth_data.py (mpmath 60 digits; primes to 2e8 by an own sieve). Do not edit.\nwindow.DG = " + json.dumps(data) + ";\n")
print("wrote", OUT.name, OUT.stat().st_size, "bytes;", [(a['name'][:22], a['per_step']) for a in algos])
