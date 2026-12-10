"""ข้อ 6 — y′ + y/n = eˣ yⁿ⁺¹ (n = 3): v = y⁻ⁿ gives v′ − v = −n eˣ, so v = (C − n x)eˣ: y⁻³ = (C − 3x)eˣ.

The answer is the coefficient of x eˣ in y⁻ⁿ: −3. ``check`` integrates with RK4 and fits y⁻ⁿ on {x eˣ, eˣ}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"n": 3}
ANSWER = -3.0
VARIANTS = [{"n": 1}, {"n": 2}, {"n": 4}]
TOL = 1e-7


def solve(n=3):
    return float(-n)


def check(n=3):
    xs = sample(0.0, 0.4)
    ys = trajectory(lambda x, s: [math.exp(x) * s[0] ** (n + 1) - s[0] / n], 0.0, [0.5], xs)
    return project(xs, [y ** -n for y in ys], [lambda x: x * math.exp(x), lambda x: math.exp(x)])[0]
