# SPDX-License-Identifier: GPL-3.0-only
"""rhp.primefree — the pieces of ζ that need NO primes, and the pieces that do; the continuous factor flow and the order of the factors.

Written 2026-12-18; registered first in ContextPlease/claude/scratchpad/2026-12-18_continuous_pathway/PREREG.md.

Two spaces, one split in each (the explicit-formula duality, ESTABLISHED):
  x-space (the primes' domain):  ψ(x) = x − Σ_ρ x^ρ/ρ − ln 2π − ½ ln(1 − x⁻²).   CLEAN GEODESIC L(x) = x (the pole term, 'the path of least primes': no prime, no zero).
                                  BEND = the zero sum Σ_ρ x^ρ/ρ (zeros only; no primes).  The staircase ψ is where the primes show.
  t-space (the zeros' domain):    N(t) = θ(t)/π + 1 + S(t);  ζ(½+it) = e^{−iθ(t)} Z(t);  χ(½+it) = e^{−2iθ(t)}.  CLEAN GEODESIC = the Γ-factor winding θ(t) (the equator's rotation).
                                  Z(t) = 2 Σ_{n ≤ N} n^{−½} cos(θ − t ln n) + R is the Riemann–Siegel main sum over ALL integers n ≤ √(t/2π): no factorisation, no sieve, no prime list.
Nothing in this file calls a sieve except `spf_table` and `group_sizes`, which are the MEASUREMENT side of the order test (they count integers); `flow_group_size` is the prime-free prediction.
Labels: ESTABLISHED (textbook formulas, from memory where stated: the Riemann–Siegel first correction C0 is checked in the tests against mpmath's siegelz, not trusted); OURS-CALCULATED (what the tests measure).
"""
from __future__ import annotations
import math
import numpy as np

from .extinction import buchstab, GAMMA


# ── t-space: the Γ-factor geodesic and the integer-only Z(t) ──────────────────────────────────
def theta(t):
    """Riemann–Siegel θ(t) = arg Γ(¼ + it/2) − (t/2) ln π, asymptotic series (accurate to ~1e-8 for t ≥ 10)."""
    t = np.asarray(t, float)
    return t / 2 * np.log(t / (2 * math.pi)) - t / 2 - math.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)


def theta_prime(t):
    """θ′(t) ≈ ½ ln(t/2π): the angular speed of the geodesic; π/θ′ is the mean zero spacing."""
    return 0.5 * np.log(np.asarray(t, float) / (2 * math.pi))


def chi_on_line(t):
    """χ(½+it) = e^{−2iθ(t)}: the reflection factor of ξ(s) = ξ(1−s) ON the equator: unit modulus, pure rotation, no prime anywhere."""
    return np.exp(-2j * theta(t))


def gram_points(k0, k1):
    """Gram points g_k, θ(g_k) = kπ, k = k0..k1−1 (k ≥ 0, so t ≥ 17.846 where θ is increasing): the zeros of cos θ, i.e. the n = 1 term alone.  Bisection on θ."""
    out = []
    for k in range(k0, k1):
        lo, hi = 17.8, 17.8 + 2 * math.pi * (k + 2)   # θ(hi) > kπ always: θ grows faster than t
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if float(theta(mid)) < k * math.pi:
                lo = mid
            else:
                hi = mid
        out.append(0.5 * (lo + hi))
    return np.array(out)


def _psi_rs(p):
    """Riemann–Siegel Ψ(p) = cos(2π(p² − p − 1/16)) / cos(2πp)  (first-correction shape, from memory)."""
    return np.cos(2 * math.pi * (p * p - p - 1 / 16)) / np.cos(2 * math.pi * p)


def z_integers(t, correction=False):
    """Hardy Z(t) from the integers n ≤ N = ⌊√(t/2π)⌋ only.  correction=True adds the first Riemann–Siegel term C0 = (−1)^{N−1}(t/2π)^{−¼} Ψ(p), p = √(t/2π) − N."""
    t = np.atleast_1d(np.asarray(t, float))
    r = np.sqrt(t / (2 * math.pi))
    N = np.floor(r).astype(int)
    th = theta(t)
    out = np.zeros_like(t)
    for n in range(1, int(N.max()) + 1):
        m = N >= n
        out[m] += n ** -0.5 * np.cos(th[m] - t[m] * math.log(n))
    out *= 2.0
    if correction:
        p = r - N
        out += ((-1.0) ** (N - 1)) * (t / (2 * math.pi)) ** -0.25 * _psi_rs(p)
    return out


def z_integers_random_phase(t, seed, correction=False):
    """NULL for z_integers: the same moduli n^{−½} and rotation rates ln n, but a fixed random phase per integer.  If the integers' arithmetic does not matter, this matches as well."""
    rng = np.random.default_rng(seed)
    t = np.atleast_1d(np.asarray(t, float))
    r = np.sqrt(t / (2 * math.pi)); N = np.floor(r).astype(int)
    ph = rng.uniform(0, 2 * math.pi, int(N.max()) + 2); ph[1] = 0.0   # n = 1 keeps cos θ so the null is not handicapped at the first term
    th = theta(t); out = np.zeros_like(t)
    for n in range(1, int(N.max()) + 1):
        m = N >= n
        out[m] += n ** -0.5 * np.cos(th[m] - t[m] * math.log(n) + ph[n])
    return 2.0 * out


def match_zeros(tgrid, z, zeros, window=0.25, spurious_window=0.5):
    """Score sign changes of z(t) against cited zeros.  Returns (matched fraction, #spurious sign changes, #sign changes).
    A zero is matched if a sign change lies within ±window·(mean spacing 2π/ln(γ/2π)); a sign change is spurious if no zero lies within ±spurious_window·spacing."""
    s = np.sign(z); idx = np.nonzero(s[1:] * s[:-1] < 0)[0]
    tc = 0.5 * (tgrid[idx] + tgrid[idx + 1])
    sp = lambda g: 2 * math.pi / math.log(g / (2 * math.pi))
    zeros = np.asarray(zeros, float)
    hit = 0
    for g in zeros:
        if tc.size and np.min(np.abs(tc - g)) <= window * sp(g):
            hit += 1
    spur = 0
    for c in tc:
        if np.min(np.abs(zeros - c)) > spurious_window * sp(c):
            spur += 1
    return hit / len(zeros), spur, int(tc.size)


def gram_single_zero_fraction(gram, zeros):
    """Fraction of Gram intervals [g_k, g_{k+1}) containing exactly one cited zero (Gram's law, the n = 1 geodesic alone)."""
    zeros = np.asarray(zeros, float)
    cnt = np.histogram(zeros, bins=gram)[0]
    return float(np.mean(cnt == 1)), cnt


# ── x-space: the clean geodesic and the bend ──────────────────────────────────────────────────
def clean_geodesic_x(x):
    """L(x) = x: the pole term of ψ(x); needs neither a prime nor a zero."""
    return np.asarray(x, float)


def zero_sum(x, gammas):
    """Σ_ρ x^ρ/ρ over ρ = ½ ± iγ (pairs combined): 2 Re[x^{½+iγ}/(½+iγ)] summed over γ.  Uses ZEROS only."""
    x = np.asarray(x, float)[:, None]; g = np.asarray(gammas, float)[None, :]
    rho = 0.5 + 1j * g
    return (2 * np.real(np.exp(rho * np.log(x)) / rho)).sum(axis=1)


def psi_staircase(x, spf=None, N=None):
    """ψ(x) = Σ_{n ≤ x} Λ(n) for real x ≥ 2 (the PRIME side: built from a sieve).  Λ from the smallest-prime-factor table `spf`."""
    from .wrap import primes_to
    xs = np.asarray(x, float); Nmax = int(xs.max()) + 1
    P = primes_to(Nmax).astype(np.int64)
    # jumps ln p at every prime power p^k ≤ Nmax
    pos, w = [], []
    for p in P:
        q = int(p); lp = math.log(p)
        while q <= Nmax:
            pos.append(q); w.append(lp); q *= int(p)
    pos = np.array(pos); w = np.array(w); o = np.argsort(pos); pos, w = pos[o], w[o]
    cum = np.cumsum(w)
    idx = np.searchsorted(pos, xs, side="right") - 1
    return np.where(idx >= 0, cum[np.clip(idx, 0, None)], 0.0)


# ── the continuous factor flow and the order ──────────────────────────────────────────────────
_OM = None


def _omega_table():
    global _OM
    if _OM is None:
        _OM = buchstab(umax=30.0, h=1.0 / 2000)
    return _OM


def omega_at(u):
    """Buchstab ω(u), from the delay equation (U ω)′ = ω(U−1); no prime enters."""
    g, w = _omega_table()
    return np.interp(np.asarray(u, float), g, w)


def flow_group_size(x, p):
    """PRIME-FREE prediction of how many integers n ≤ x have smallest prime factor p: (x/p)·ω(u)/ln p, u = ln(x/p)/ln p.  p enters only as the scale at which the flow is read."""
    p = np.asarray(p, float)
    u = np.log(x / p) / np.log(p)
    return (x / p) * omega_at(u) / np.log(p)


def flow_group_size_with_boundary(x, p):
    """POST-HOC variant (added after the registered formula MISSED, PREREG Addendum B/C): ((x/p)·ω(u) − p)/ln p, the Buchstab asymptotics Φ(z,y) = (zω(U) − y)/ln y + O(z/ln²y) (from memory)
    with the boundary term −y.  No parameter.  `flow_group_size` is kept unchanged: it fails near p ≈ √x (predicts 196 where the count is 2) and is a data point."""
    p = np.asarray(p, float)
    u = np.log(x / p) / np.log(p)
    return ((x / p) * omega_at(u) - p) / np.log(p)


def flow_blind_group_size(x, p):
    """CONTROL: the same with the flow replaced by its asymptotic constant e^{−γ} (no U-dependence)."""
    p = np.asarray(p, float)
    return (x / p) * math.exp(-GAMMA) / np.log(p)


def spf_table(N):
    """Smallest prime factor of every n ≤ N (MEASUREMENT side: counts integers).  spf[0] = spf[1] = 0."""
    spf = np.zeros(N + 1, np.int32)
    for p in range(2, int(N ** 0.5) + 1):
        if spf[p] == 0:
            seg = spf[p * p::p]
            seg[seg == 0] = p
    z = np.nonzero(spf == 0)[0]; z = z[z >= 2]
    spf[z] = z.astype(np.int32)
    return spf


def gpf_table(N, spf=None):
    """Greatest prime factor of every n ≤ N (MEASUREMENT side), by dividing out spf."""
    spf = spf_table(N) if spf is None else spf
    g = np.zeros(N + 1, np.int32)
    # vectorised: g[n] = max(spf[n], g[n // spf[n]]) in increasing n
    g[2:] = spf[2:]
    for n in range(4, N + 1):
        s = spf[n]
        if s != n:
            m = g[n // s]
            g[n] = m if m > s else s
    return g


def group_sizes(spf, N):
    """g(p) = #{2 ≤ n ≤ N : spf(n) = p} for every prime p ≤ N: returns (primes, counts)."""
    c = np.bincount(spf[2:N + 1], minlength=N + 1)
    p = np.nonzero(c)[0]
    return p, c[p]
