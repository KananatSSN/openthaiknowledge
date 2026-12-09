"""ข้อ 7 — f(x) = ∫₁^(x²) 2√t g(t²) dt: f(−1) = 0 and f′(x) = 4x|x| g(x⁴), so by parts ∫₋₁⁰ f = ∫₋₁⁰ 4x³ g(x⁴) dx = −∫₀¹ g (u = x⁴); the
sum is 0.

A "show that" item; the answer records ∫₋₁⁰ f + ∫₀¹ g for g a polynomial (coefficients, highest first; printed: any g): 0.
``solve`` uses the identity; ``check`` evaluates both integrals by nested Simpson's rule (the inner one after t = s², to stay smooth).
"""

from otk.sheets.ssru72761_math._ana import poly
from otk.sheets.ssru72762_math.q09 import _simpson

PARAMS = {"g": (1.0, 0.0, 1.0)}
ANSWER = 0.0
VARIANTS = [{"g": (1.0,)}, {"g": (3.0, -2.0)}, {"g": (1.0, 0.0, 0.0, -4.0)}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the value of the sum for a polynomial g."


def solve(g=(1.0, 0.0, 1.0)):
    return 0.0


def check(g=(1.0, 0.0, 1.0)):
    def f(x):
        return _simpson(lambda s: 4 * s * s * poly(g, s ** 4), 1.0, abs(x), 100)

    return _simpson(f, -1.0, 0.0, 100) + _simpson(lambda x: poly(g, x), 0.0, 1.0)
