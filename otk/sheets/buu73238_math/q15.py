"""ข้อ 15 — สลับลำดับ ∫₀¹∫₀^{x²} f dy dx = ∫₀¹∫_{√y}^{1} f dx dy.

The answer records the new bounds (y from 0 to 1, x from y^{1/2} to 1) as ((0, 1), 0.5, 1) and the value for the test integrand
f = xy, ∫₀¹x⁵/2 dx = 1/12. ``solve`` integrates the swapped order in closed form; ``check`` the original order by Gauss
quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"n": 2}
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 4}]
TOL = 1e-10


def solve(n=2):
    # ∫₀¹ y ∫_{y^{1/n}}^1 x dx dy = ∫₀¹ y (1 − y^{2/n})/2 dy
    return ((0.0, 1.0), 1 / n, 1.0, (0.5 - 1 / (2 + 2 / n)) / 2)


def check(n=2):
    return ((0.0, 1.0), 1 / n, 1.0, gauss(lambda x: gauss(lambda y: x * y, 0.0, x ** n), 0.0, 1.0))


ANSWER = solve()
