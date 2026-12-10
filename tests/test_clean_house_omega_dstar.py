"""Clean House (2026-12-10) over the Omega / d* record: the stored outcomes have no FAILS, and the pieces of the digit-growth page that can be recomputed quickly are recomputed here
without calling rhp.omega_dstar or rhp.gapdigits (mpmath, numpy and a sieve written in this test)."""
import json
import math
import pathlib
import numpy as np
import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_stored_outcomes_have_no_failures_and_all_claims_present():
    R = json.loads((ROOT / "experiments" / "clean_house_omega_dstar.json").read_text())
    ids = {r["id"] for r in R}
    assert {"H1", "H2", "H3", "H4", "H5", "H6a", "H6b", "H6c", "H6d", "H7", "H7b", "H8", "H9", "H10", "H11", "H12"} <= ids
    assert not [r["id"] for r in R if r["outcome"] in ("FAILS", "UNRUNNABLE")]
    assert {r["outcome"] for r in R} <= {"HOLDS", "HOLDS-WITH-CHANGE", "DEFINITIONAL"}


def test_omega_dstar_gap_side_closed_forms():
    mp.mp.dps = 40          # other tests in this suite change the global precision
    W = mp.lambertw(1).real
    x = mp.mpf("0.5")
    for _ in range(300):
        x = mp.e ** (-x)
    assert abs(x - W) < mp.mpf(10) ** -35
    xs = mp.e ** W
    assert abs(xs * mp.log(xs) - 1) < mp.mpf(10) ** -35 and abs(xs - 1 / W) < mp.mpf(10) ** -35
    assert abs(mp.log10(xs) - W / mp.log(10)) < mp.mpf(10) ** -35


def test_ceiling_descent_gains_dstar_digits_per_step():
    mp.mp.dps = 40          # other tests in this suite change the global precision
    W = mp.lambertw(1).real
    x = mp.mpf(1)
    errs = []
    for _ in range(80):
        x = mp.e ** (-x)
        errs.append(abs(x - W))
    rate = float(-(mp.log10(errs[70]) - mp.log10(errs[30])) / 40)
    assert abs(rate - float(W / mp.log(10))) < 1e-9


def _primes(n):
    s = np.ones(n + 1, bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def test_decade_table_and_the_li_prediction():
    mp.mp.dps = 40          # other tests in this suite change the global precision
    P = _primes(1_100_000)
    for m, count, tol in ((3, 1061, 8e-3), (4, 8363, 3e-3), (5, 68906, 2e-3)):
        a, b = 10 ** m, 10 ** (m + 1)
        i0, i1 = np.searchsorted(P, a), np.searchsorted(P, b)
        g = np.diff(P[i0:i1 + 1])
        assert len(g) == count
        smooth = float((b - a) / (mp.li(b) - mp.li(a)))
        geo = math.log(math.sqrt(a * b))
        assert abs(g.mean() - smooth) / smooth < tol and abs(g.mean() - geo) > 0.3     # li reproduces the mean gap; the geometric midpoint leaves the +0.4 offset


def test_page_data_agrees_with_a_fresh_computation():
    mp.mp.dps = 40          # other tests in this suite change the global precision
    t = (ROOT / "visualizations" / "javascript" / "digit_growth_data.js").read_text()
    D = json.loads(t[t.index("window.DG = ") + len("window.DG = "):].rstrip().rstrip(";"))
    W = mp.lambertw(1).real
    assert abs(mp.mpf(D["omega"]) - W) < mp.mpf(10) ** -45 and abs(mp.mpf(D["d_star"]) - W / mp.log(10)) < mp.mpf(10) ** -35
    P = _primes(200_000)
    for r in D["decades"][:4]:
        a, b = 10 ** r["m"], 10 ** (r["m"] + 1)
        i0, i1 = np.searchsorted(P, a), np.searchsorted(P, b)
        g = np.diff(P[i0:i1 + 1])
        assert r["primes"] == len(g) and abs(r["mean_gap"] - g.mean()) < 1e-12 and sum(r["hist"]) + r["tail"] == len(g)
