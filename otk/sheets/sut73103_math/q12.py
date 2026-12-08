"""ข้อ 12 — ผลเฉลยชัดแจ้งของ (a x + b y + c) dx + (b x + e) dy = 0 (a = 2, b = 1, c = 0, e = −4).

The potential is (a/2)x² + b xy + c x + e y = C, so y = (C − (a/2)x² − c x)/(b x + e).
The answer is (coefficient of x², of x) in the numerator over b x + e: (−1, 0), i.e.
y = (C − x²)/(x − 4) = (x² + c)/(4 − x).

``check`` integrates with RK4 and fits y(bx + e) to {x², x, 1}.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 2.0, "b": 1.0, "c": 0.0, "e": -4.0}
ANSWER = (-1.0, 0.0)
VARIANTS = [{"a": 4.0}, {"c": 3.0}, {"b": 2.0, "e": -6.0}]
TOL = 1e-7


def solve(a=2.0, b=1.0, c=0.0, e=-4.0):
    return (-a / 2, -c)


def check(a=2.0, b=1.0, c=0.0, e=-4.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [-(a * x + b * s[0] + c) / (b * x + e)], 0.0, [1.0], xs)
    fit = project(xs, [y * (b * x + e) for x, y in zip(xs, ys)], [lambda x: x * x, lambda x: x, lambda x: 1.0])
    return (fit[0], fit[1] + 0.0)
