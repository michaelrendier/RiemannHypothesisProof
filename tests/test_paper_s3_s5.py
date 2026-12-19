# SPDX-License-Identifier: GPL-3.0-only
"""Independent recomputation of paper §3.1 (π is the factor that centres the reflection), §3.2 (θ = πσ) and §5.1 (the amplitude
Lagrangian's current).  Added 2026-12-18 (Clean House) so the :CALCULATED labels in those sections rest on code the test suite runs.
Written for the check, not copied from experiments/half_is_the_equator.py or the archived noether_derivation.py.
What a FALSE claim would return: if π^(−s/2) were not the centring factor, |Ξ(s)−Ξ(1−s)| would not be ~0 (the π-free pair would be
too); the π-free pair is asserted to be FAR from 0, so the test can fail in both directions."""
import math
import mpmath as mp



def at30(f):
    """Run a test at 30 digits: other test modules change the global mpmath precision (measured 2026-12-18: the first run of these
    tests failed in the full suite, passed alone), so the precision is scoped to each test."""
    import functools

    @functools.wraps(f)
    def w(*a, **k):
        with mp.workdps(30):
            return f(*a, **k)
    return w


PTS = [(0.3, 7.1), (0.8, 2.5), (0.25, 14.0), (0.62, 0.4)]


def Xi(s):
    return mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def NoPi(s):
    return mp.gamma(s / 2) * mp.zeta(s)


@at30
def test_s31_pi_centres_the_reflection():
    for re_, im_ in PTS:
        s = mp.mpc(re_, im_)
        assert abs(Xi(s) - Xi(1 - s)) < mp.mpf(10) ** -28           # with π^(−s/2): symmetric to working precision
        assert abs(NoPi(s) - NoPi(1 - s)) > mp.mpf(10) ** -6        # without it: not (paper table: 1.15e-5 … 1.54)


@at30
def test_s32_theta_pi_sigma_is_exact_reflection():
    for sigma in (0.0, 0.25, 0.5, 0.75, 1.0):
        theta = math.pi * sigma
        assert abs((math.pi - theta) / math.pi - (1 - sigma)) < 1e-15     # θ ↦ π−θ is σ ↦ 1−σ
    assert abs(math.pi * 0.5 - math.pi / 2) == 0                           # fixed point θ = π/2 at σ = ½ (bookkeeping, DEFINITIONAL)


@at30
def test_s51_current_vanishes_only_at_half_and_product_is_e_minus_E():
    for E in (0.5, 1.0, math.log(7), 3.0):
        L = lambda s: mp.e ** (-s * E) + mp.e ** (-(1 - s) * E)
        J = lambda s: -mp.diff(L, s)
        assert abs(J(mp.mpf(1) / 2)) < mp.mpf(10) ** -25
        assert abs(J(mp.mpf("0.4"))) > 1e-3 and abs(J(mp.mpf("0.6"))) > 1e-3     # a wrong centre would show a non-zero current here
        assert mp.diff(L, mp.mpf("0.3"), 2) > 0                                  # ∂²L/∂σ² > 0 (unique minimum)
        for s in (mp.mpf("0.2"), mp.mpf("0.5"), mp.mpf("0.9")):
            assert abs(mp.e ** (-s * E) * mp.e ** (-(1 - s) * E) - mp.e ** (-E)) < mp.mpf(10) ** -25   # J_fwd × |J_bwd| = e^(−E)


@at30
def test_row45_in_phase_quadrature_balance():
    """Catalogue row 4.5 (was labelled :CALCULATED with 'follows from 4.4' and no code): Q/I = e^((2σ−1)E), = 1 at σ = ½, phase arctan 1 = π/4.
    I = e^(−σE) (forward amplitude), Q = e^(−(1−σ)E) (backward amplitude)."""
    for E in (0.5, 1.0, math.log(7)):
        for s in (0.1, 0.3, 0.7, 0.9):
            assert abs(math.exp(-(1 - s) * E) / math.exp(-s * E) - math.exp((2 * s - 1) * E)) < 1e-12
            assert abs(math.exp((2 * s - 1) * E) - 1) > 1e-3                       # off the line the ratio is not 1
        assert math.exp((2 * 0.5 - 1) * E) == 1.0 and abs(math.atan(1.0) - math.pi / 4) < 1e-15


@at30
def test_row48_zero_counting_phase_fluctuates_about_minus_half():
    """Catalogue row 4.8: θ(γₙ)/π − (n−1) fluctuates about −½ (criterion fixed before the run: mean of the first 60 within 0.1 of −½;
    the 2026-12-18 run over the first 100 gave mean −0.4999, sd 0.218, range −0.998 … −0.044)."""
    vals = [float(mp.siegeltheta(mp.zetazero(n).imag) / mp.pi - (n - 1)) for n in range(1, 61)]
    assert abs(sum(vals) / len(vals) + 0.5) < 0.1
    assert -1.5 < min(vals) and max(vals) < 0.5


@at30
def test_s72_hub_direction_equals_minus_theta():
    """Paper 7.2: arg(iζ′(½+iγₙ)) ≡ −θ(γₙ) (mod π), n = 1…10, agreement 1e-6 (claimed bound; measured 3e-30 at 30 digits)."""
    for n in range(1, 11):
        g = mp.zetazero(n).imag
        a = mp.arg(1j * mp.zeta(mp.mpf(1) / 2 + 1j * g, derivative=1)) % mp.pi
        b = (-mp.siegeltheta(g)) % mp.pi
        d = abs(a - b); d = min(d, mp.pi - d)
        assert d < mp.mpf(10) ** -6


@at30
def test_s73_angular_velocity_is_theta_prime():
    """Paper 7.3: θ′(t) = ½ Re ψ(¼+it/2) − ½ ln π (checked against numerical d/dt of the Riemann–Siegel θ at six t, 5 digits); θ′ changes
    sign near 2π (the paper's 6.30 is a grid reading; the root is 6.2898)."""
    th = lambda t: mp.re(mp.digamma(mp.mpf(1) / 4 + 1j * t / 2)) / 2 - mp.log(mp.pi) / 2
    for t in (1, 5, 10, 20, 50, 100):
        t = mp.mpf(t)
        assert abs(th(t) - mp.diff(mp.siegeltheta, t)) < mp.mpf(10) ** -5 * abs(th(t))
    root = mp.findroot(th, 6.3)
    assert 6.25 < root < 6.35 and th(mp.mpf(6.0)) < 0 < th(mp.mpf(6.6))


@at30
def test_s74_gram_points_on_the_real_axis():
    """Paper 7.4: Gram points g₀…g₅ = 17.846, 23.170, 27.670, 31.718, 35.467, 38.999 (θ(gₖ) = kπ), Im ζ ≤ 5e-15 there."""
    paper = [17.846, 23.170, 27.670, 31.718, 35.467, 38.999]
    for k, want in enumerate(paper):
        g = mp.findroot(lambda t: mp.siegeltheta(t) - k * mp.pi, 17.8 + 5 * k)
        assert abs(float(g) - want) < 6e-4
        assert abs(mp.im(mp.zeta(mp.mpf(1) / 2 + 1j * g))) < 5e-15
