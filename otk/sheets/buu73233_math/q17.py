"""ข้อ 17 — สลับลำดับ: ∫₁⁴∫₂^{y+1} f dx dy = ∫₂⁵∫_{x−1}⁴ f dy dx.

The answer records the new bounds ((x from 2 to 5), (y from x − 1 to 4)) as ((2, 5), (slope 1, intercept −1), 4) and the value of
both integrals for the test integrand f = xy. ``check`` integrates in the original order by Gauss quadrature; ``solve`` in the
swapped order in closed form.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 4.0, "k": 1.0}
VARIANTS = [{"b": 6.0}, {"k": 0.0}, {"b": 3.0, "k": -1.0}]
TOL = 1e-9


def solve(b=4.0, k=1.0):
    x0, x1 = 2.0, b + k
    # ∫_{x0}^{x1} x ∫_{x−k}^{b} y dy dx = ∫ x (b² − (x − k)²)/2 dx
    def F(x):
        return b * b * x * x / 4 - (x ** 4 / 4 - 2 * k * x ** 3 / 3 + k * k * x * x / 2) / 2
    return ((x0, x1), (1.0, -k), b, F(x1) - F(x0))


def check(b=4.0, k=1.0):
    a = 2.0 - k
    value = gauss(lambda y: gauss(lambda x: x * y, 2.0, y + k), a, b)
    return ((2.0, b + k), (1.0, -k), b, value)


ANSWER = solve()
