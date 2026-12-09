"""ข้อ 7 — f(x) = ∫₁^(−x) 2g(t²) dt: f(−1) = 0 and f′(x) = −2g(x²), so by parts ∫₋₁⁰ f = ∫₋₁⁰ 2xg(x²) dx = −∫₀¹ g (u = x²); the sum is 0.

A "show that" item; the answer records ∫₋₁⁰ f + ∫₀¹ g for g a polynomial (coefficients, highest first; printed: any g): 0.
``solve`` uses the identity; ``check`` evaluates both integrals by nested Simpson's rule.
"""

from otk.sheets.ssru72761_math._ana import poly

PARAMS = {"g": (1.0, 0.0, 1.0)}
ANSWER = 0.0
VARIANTS = [{"g": (1.0,)}, {"g": (3.0, -2.0)}, {"g": (1.0, 0.0, 0.0, -4.0)}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the value of the sum for a polynomial g."


def _simpson(h, lo, hi, m=200):
    w = (hi - lo) / m
    return sum((1 if k in (0, m) else 4 if k % 2 else 2) * h(lo + k * w) for k in range(m + 1)) * w / 3


def solve(g=(1.0, 0.0, 1.0)):
    return 0.0


def check(g=(1.0, 0.0, 1.0)):
    def f(x):
        return _simpson(lambda t: 2 * poly(g, t * t), 1.0, -x, 100)

    return _simpson(f, -1.0, 0.0, 100) + _simpson(lambda x: poly(g, x), 0.0, 1.0)
