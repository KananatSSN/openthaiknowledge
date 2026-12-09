"""ข้อ 18 — แนววิถีตั้งฉากกับ yᵐ = Cx (m = 3): the family has y′ = y/(m x), the trajectories y′ = −m x/y, so
y² + m x² = K: 3x² + y² = K. The answer is m, the coefficient of x² beside y².

``check`` integrates the perpendicular field (from a finite-difference slope of the family) with RK4 and fits y² on {x², 1}.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"m": 3.0}
ANSWER = 3.0
VARIANTS = [{"m": 1.0}, {"m": 2.0}, {"m": 5.0}]
TOL = 1e-6


def solve(m=3.0):
    return m


def check(m=3.0):
    def slope(x, y):
        c = y ** m / x
        h = 1e-6
        return ((c * (x + h)) ** (1 / m) - (c * (x - h)) ** (1 / m)) / (2 * h)

    xs = sample(0.5, 1.0)
    ys = trajectory(lambda x, s: [-1 / slope(x, s[0])], 0.5, [2.0], xs)
    return -project(xs, [y * y for y in ys], [lambda x: x * x, lambda x: 1.0])[0]
