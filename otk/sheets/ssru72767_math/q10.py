"""ข้อ 7 — f(x) = ∫₁^(x²) g(t)/√t dt (x > 0): f(1) = 0 and f′(x) = 2g(x²), so by parts ∫₀¹ f = −∫₀¹ 2xg(x²) dx = −∫₀¹ g (u = x²); so
∫₀¹ (f + g) = 0.

A "show that" item; the answer records ∫₀¹ (f + g) for g a polynomial (coefficients, highest first; printed: any g): 0. ``solve`` uses
the identity; ``check`` evaluates by nested Simpson's rule (the inner integral after t = s², ∫₁ˣ 2g(s²) ds, to stay smooth).
"""

from otk.sheets.ssru72761_math._ana import poly
from otk.sheets.ssru72762_math.q09 import _simpson

PARAMS = {"g": (1.0, 0.0, 1.0)}
ANSWER = 0.0
VARIANTS = [{"g": (1.0,)}, {"g": (3.0, -2.0)}, {"g": (1.0, 0.0, 0.0, -4.0)}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the value of the integral for a polynomial g."


def solve(g=(1.0, 0.0, 1.0)):
    return 0.0


def check(g=(1.0, 0.0, 1.0)):
    def f(x):
        return _simpson(lambda s: 2 * poly(g, s * s), 1.0, x, 100)

    return _simpson(lambda x: f(x) + poly(g, x), 0.0, 1.0, 100)
