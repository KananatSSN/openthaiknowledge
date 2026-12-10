"""ข้อ 7 — แนววิถีตั้งฉากกับ y = 1/(x + c): the family has y′ = −y², the trajectories y′ = 1/y², so y³ = 3x + C.

The answer is the coefficient 3. ``check`` takes the family's slope by differencing y = 1/(x + c) through each point,
integrates −1/slope with RK4, and fits y³ on {x, 1}.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"p": 1.0}
ANSWER = 3.0
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 3.0}]
TOL = 1e-6


def solve(p=1.0):
    """Family y = p/(x + c): y′ = −y²/p, trajectories y² y′ = p, y³ = 3p x + C."""
    return 3 * p


def check(p=1.0):
    def slope(x, y):
        c = p / y - x
        h = 1e-6
        return (p / (x + h + c) - p / (x - h + c)) / (2 * h)

    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [-1 / slope(x, s[0])], 0.0, [1.0], xs)
    return project(xs, [y ** 3 for y in ys], [lambda x: x, lambda x: 1.0])[0]
