# SPDX-License-Identifier: GPL-3.0-only
"""Tests for rhp.primefree (2026-12-18).  Each compares two independently computed quantities; the registered predictions that MISSED are not asserted here
(they stay documented in ContextPlease/claude/scratchpad/2026-12-18_continuous_pathway/PREREG.md Addenda B, C)."""
import math
import numpy as np
import mpmath as mp
from rhp import primefree as pf


def test_chi_is_unit_rotation_on_the_line():
    t = np.array([15.0, 50.0, 200.0])
    assert np.allclose(np.abs(pf.chi_on_line(t)), 1.0)
    for ti in t:  # independent side: mpmath's chi(s) = pi^(s-1/2) Gamma((1-s)/2)/Gamma(s/2)
        s = mp.mpc(0.5, ti); chi = mp.pi ** (s - 0.5) * mp.gamma((1 - s) / 2) / mp.gamma(s / 2)
        assert abs(complex(chi) - pf.chi_on_line(ti)) < 1e-6


def test_gram_points_hit_k_pi():
    g = pf.gram_points(0, 5)
    assert np.allclose(pf.theta(g), np.arange(5) * math.pi, atol=1e-9)


def test_integer_only_Z_matches_siegelz():
    tt = np.linspace(20, 120, 15)
    zm = np.array([float(mp.siegelz(t)) for t in tt])
    assert np.sqrt(np.mean((pf.z_integers(tt, True) - zm) ** 2)) < 0.05      # measured 0.0014 on [20,270]
    assert np.sqrt(np.mean((pf.z_integers(tt, False) - zm) ** 2)) > 0.05     # the correction term matters


def test_integer_Z_finds_the_cited_zeros_and_a_random_phase_null_does_not():
    zs = np.loadtxt('data/zeros_1_to_3600.csv', comments='#')
    zc = zs[(zs >= 17.846) & (zs < 270)]      # below t ~ 120 there are <= 4 integer terms and the null cannot differ; the run used t < 270
    tg = np.arange(17.0, 275.0, 0.004)
    m, sp, _ = pf.match_zeros(tg, pf.z_integers(tg, True), zc)
    assert m >= 0.95 and sp <= 3
    nm = [pf.match_zeros(tg, pf.z_integers_random_phase(tg, sd), zc)[0] for sd in range(4)]
    assert max(nm) < m - 0.1


def test_zero_sum_rebuilds_the_staircase_and_jittered_zeros_do_not():
    zs = np.loadtxt('data/zeros_1_to_3600.csv', comments='#')[:400]
    xs = np.sort(np.random.default_rng(5).uniform(1e4, 2e5, 120))
    tgt = (pf.psi_staircase(xs) - pf.clean_geodesic_x(xs) + math.log(2 * math.pi)) / np.sqrt(xs)
    r = np.corrcoef(tgt, -pf.zero_sum(xs, zs) / np.sqrt(xs))[0, 1]
    sp = 2 * np.pi / np.log(zs / (2 * np.pi)); jz = zs + np.random.default_rng(1).uniform(-0.4, 0.4, len(zs)) * sp
    rj = np.corrcoef(tgt, -pf.zero_sum(xs, jz) / np.sqrt(xs))[0, 1]
    assert r > 0.9 and abs(rj) < 0.5


def test_flow_group_sizes_with_boundary_term_and_the_registered_form_failure_is_kept():
    X = 200_000; spf = pf.spf_table(X); p, c = pf.group_sizes(spf, X)
    m = (p >= 5) & (p <= int(X ** 0.5)); pp = p[m].astype(float); g = c[m].astype(float)
    top = pp > 0.95 * X ** 0.5
    assert np.all(pf.flow_group_size(X, pp[top]) > 5 * g[top])          # the registered form overshoots near sqrt(x) (kept as data)
    ok = np.abs(g / pf.flow_group_size_with_boundary(X, pp) - 1) <= 1.5 / np.log(pp)
    assert ok.mean() > 0.85                                              # measured 0.941 at x = 2e6


def test_spf_gpf_tables():
    s = pf.spf_table(100); g = pf.gpf_table(100, s)
    assert s[91] == 7 and g[91] == 13 and s[97] == 97 and g[97] == 97 and s[64] == 2 and g[64] == 2
