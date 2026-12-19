"""Bake the numbers for michaelrendier.github.io/gallery/RiemannHypothesisProof.html (2026-12-18, Clean House pass).

Writes gallery/RiemannHypothesisProof_data.js into the site checkout (path argv[1], default ../michaelrendier.github.io).
Every number here is COMPUTED with mpmath or read from experiments/gap_decades.json (which came from a sieve written for
clean_house_omega_dstar.py); nothing is typed in. The page recomputes Omega with its own Newton loop and the mean gaps
from 9*10^m / primes, and compares: the check is browser-against-baked, not the page against its own formulas.
Run:  .venv/bin/python experiments/build_site_gallery_data.py
"""
import json, sys, pathlib
from mpmath import mp, mpf, lambertw, log, li, exp
mp.dps = 40
root = pathlib.Path(__file__).resolve().parents[1]
site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else root.parent / "michaelrendier.github.io")
omega = lambertw(1).real
dstar = omega / log(10)
gd = json.load(open(root / "experiments" / "gap_decades.json"))["decades"]
rows = []
for r in gd:
    m = r["m"]; a, b = mpf(10) ** m, mpf(10) ** (m + 1)
    est = (b - a) / (li(b) - li(a))           # the (b-a)/(li b - li a) estimate of H6b, recomputed here
    rows.append({"m": m, "primes": r["primes"], "mean_gap": r["mean_gap"], "li_estimate": float(est),
                 "rel_err": float((est - r["mean_gap"]) / r["mean_gap"])})
data = {"omega": str(omega)[:30], "omega_f": float(omega), "dstar": str(dstar)[:30], "dstar_f": float(dstar),
        "omega_residual": float(abs(omega - exp(-omega))), "decades": rows,
        "source": "experiments/build_site_gallery_data.py; experiments/gap_decades.json; mpmath " + __import__("mpmath").__version__}
out = site / "gallery" / "RiemannHypothesisProof_data.js"
out.write_text("window.RHP_GALLERY = " + json.dumps(data, indent=1) + ";\n")
print("wrote", out, "omega", data["omega"], "dstar", data["dstar"])
for r in rows: print(r["m"], r["primes"], round(r["mean_gap"], 4), round(r["li_estimate"], 4), f"{r['rel_err']*100:+.2f}%")
