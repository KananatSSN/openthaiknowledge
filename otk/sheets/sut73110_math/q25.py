"""ข้อ 25 — y_p ของ x²y″ + xy′ − y = k x^p (k = 21, p = 5/2): u x + v/x = k x^p/(p² − 1) = 4x^{5/2}.

The answer is the coefficient k/(p² − 1) = 4. ``check`` integrates from y(1) = y′(1) = 0 with RK4 and
fits {x^p, x, 1/x}; the x^p coefficient is the particular part.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 21.0, "p": 2.5}
ANSWER = 4.0
VARIANTS = [{"k": 6.0}, {"p": 3.0}, {"k": 10.0, "p": 4.0}]
TOL = 1e-7


def solve(k=21.0, p=2.5):
    return k / (p * p - 1)


def check(k=21.0, p=2.5):
    xs = sample(1.0, 3.0)
    ys = trajectory(lambda x, s: [s[1], (k * x ** p - x * s[1] + s[0]) / (x * x)], 1.0, [0.0, 0.0], xs)
    return project(xs, ys, [lambda x: x ** p, lambda x: x, lambda x: 1 / x])[0]
