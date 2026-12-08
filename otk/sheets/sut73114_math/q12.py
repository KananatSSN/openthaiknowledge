"""ข้อ 12 — ผลเฉลยทั่วไปของ y′ = y/x + a x/y (a = 1).

With v = y/x: x v′ = a/v, so v²/2 = a ln|x| + C and y² = 2a x² ln|x| + C x². The answer is the
coefficient 2a = 2 of x² ln|x|. ``check`` integrates with RK4 and fits y²/x² to {ln x, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 1.0}
ANSWER = 2.0
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-7
NOTE = ("No printed option is exactly right: the general solution is y² = 2x² ln|x| + Cx², and option 1 "
        "(the intended one) writes the constant without x²; the key leaves the item blank.")


def solve(a=1.0):
    return 2 * a


def check(a=1.0):
    xs = sample(1.0, 2.0)
    ys = trajectory(lambda x, s: [s[0] / x + a * x / s[0]], 1.0, [1.5], xs)
    return project(xs, [(y / x) ** 2 for x, y in zip(xs, ys)], [lambda x: math.log(x), lambda x: 1.0])[0]
