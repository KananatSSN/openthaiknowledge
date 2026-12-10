"""ข้อ 9 — ∫₋∞⁰ x/(x² + 1) dx = lim_{R→∞} [½ ln(x² + 1)]₋R⁰ = −lim ½ ln(R² + 1) = −∞: ลู่ออก.

The answer is ("diverges", −1): divergent, to −∞. ``solve`` uses the antiderivative; ``check`` computes ∫₋R⁰ by Gauss
quadrature for R = 10², 10⁴, 10⁶ (in pieces) and sees it fall without bound (about ln 100 per step).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 1.0}
ANSWER = ("diverges", -1)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]


def solve(k=1.0):
    """k scales the integrand; the improper integral is −k·∞."""
    return ("diverges", -1 if k > 0 else 1)


def check(k=1.0):
    def integral(r):
        total, hi = 0.0, 0.0
        while hi > -r:
            lo = max(-r, hi * 10 - 1)
            total += gauss(lambda x: k * x / (x * x + 1), lo, hi)
            hi = lo
        return total

    values = [integral(10.0 ** p) for p in (2, 4, 6)]
    steps = [b - a for a, b in zip(values, values[1:])]
    if all(abs(s) > 0.9 * abs(k) * math.log(100) for s in steps):
        return ("diverges", -1 if steps[-1] < 0 else 1)
    return ("converges", values[-1])
