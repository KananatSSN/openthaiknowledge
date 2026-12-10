"""ข้อ 7 — f(x) = ∫₁^(x²) g(t)√t dt: f(1) = 0 and f′(x) = 2x²g(x²) (x > 0), so by parts ∫₀¹ f = −∫₀¹ 2x³g(x²) dx = −∫₀¹ ug(u) du; so
∫₀¹ (xg(x) + f(x)) dx = 0.

A "show that" item; the answer records the integral for g a polynomial (coefficients, highest first; printed: any g): 0. ``solve``
uses the identity; ``check`` evaluates by nested Simpson's rule (the inner integral after t = s², ∫₁ˣ 2s²g(s²) ds).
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
        return _simpson(lambda s: 2 * s * s * poly(g, s * s), 1.0, x, 100)

    return _simpson(lambda x: x * poly(g, x) + f(x), 0.0, 1.0, 100)
