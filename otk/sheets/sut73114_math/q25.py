"""ข้อ 25–26 — y_p ของ y″ + p y′ + q y = a + b x (p = −2, q = −2; ข้อ 25: a = 0, b = 2 → y_p = 1 − x).

y_p = A + Bx with qB = b and pB + qA = a: B = b/q, A = (a − pB)/q. The answer is (A, B).
``check`` integrates from zero data with RK4 and fits {1, x, e^{r₁x}, e^{r₂x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"p": -2.0, "q": -2.0, "a": 0.0, "b": 2.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"a": 2.0, "b": 4.0}, {"q": -3.0}, {"p": 1.0, "q": -6.0, "a": 1.0}]
TOL = 1e-7


def solve(p=-2.0, q=-2.0, a=0.0, b=2.0):
    big_b = b / q
    return ((a - p * big_b) / q, big_b)


def check(p=-2.0, q=-2.0, a=0.0, b=2.0):
    d = math.sqrt(p * p - 4 * q)
    r1, r2 = (-p + d) / 2, (-p - d) / 2
    xs = sample(0.0, 1.0, 12)
    ys = trajectory(lambda x, s: [s[1], a + b * x - p * s[1] - q * s[0]], 0.0, [0.0, 0.0], xs)
    fit = project(xs, ys, [lambda x: 1.0, lambda x: x, lambda x: math.exp(r1 * x), lambda x: math.exp(r2 * x)])
    return fit[:2]
