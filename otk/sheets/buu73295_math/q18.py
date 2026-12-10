"""ข้อ 14 (digest 18) — the area between y = x² − 2 and y = x (meeting at x = −1, 2) out to the dashed line x = c (c = 3): the shading
does not print, so both natural readings are recorded: from x = −1, ∫₋₁²(x − x² + 2)dx + ∫₂³(x² − 2 − x)dx = 9/2 + 11/6 = 19/3;
from x = 0, 10/3 + 11/6 = 31/6.

The paper asks for the integral only; the answer records the two values. ``solve`` uses the antiderivative; ``check`` finds the
crossing by bisection and integrates |x − (x² − 2)| by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 3.0}
ANSWER = (19 / 3, 31 / 6)
VARIANTS = [{"c": 2.5}, {"c": 4.0}, {"c": 2.0}]
TOL = 1e-9
NOTE = ("The shading does not print (the transcriber left it blank); recorded as the area from x = −1 (where the curves meet) "
        "and from x = 0, each to the dashed line x = 3.")


def solve(c=3.0):
    def G(x):                                        # antiderivative of x − (x² − 2)
        return x * x / 2 - x ** 3 / 3 + 2 * x

    right = -(G(c) - G(2.0))
    return (G(2.0) - G(-1.0) + right, G(2.0) - G(0.0) + right)


def check(c=3.0):
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid > mid * mid - 2 else (lo, mid)
    cross = (lo + hi) / 2

    def gap(x):
        return abs(x - (x * x - 2))

    right = gauss(gap, cross, c)
    return (gauss(gap, -1.0, cross) + right, gauss(gap, 0.0, cross) + right)
