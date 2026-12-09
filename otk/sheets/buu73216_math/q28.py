"""ข้อ 28 — r(t) = a − b t mL/s (a = 0.2, b = 4), the first T = 5 s: ∫₀ᵀ r dt = aT − bT²/2 = 1 − 50 = −49 mL.

As printed the rate turns negative after a/b = 0.05 s, so the net amount is −49 mL; the answer records that integral.
``check`` integrates by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 0.2, "b": 4.0, "T": 5.0}
ANSWER = -49.0
VARIANTS = [{"b": 0.004}, {"T": 0.05}, {"a": 2.0, "b": 0.1}]
TOL = 1e-10
NOTE = ("The transcriber left this blank: as printed the rate 0.2 − 4t is negative after 0.05 s, so ∫₀⁵ r dt = −49 mL. "
        "Recorded as that integral.")


def solve(a=0.2, b=4.0, T=5.0):
    return a * T - b * T * T / 2


def check(a=0.2, b=4.0, T=5.0):
    return gauss(lambda t: a - b * t, 0.0, T)
