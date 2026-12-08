"""ข้อ 14 — v(x) ในข้อ 13: v′ = y₁g/W = −kx/2, so v = −(k/4)x² = −x² (k = 4). The answer is −k/4 = −1.

``check`` integrates v′ = y₁g/W with a finite-difference Wronskian and fits v to {x², 1}.
"""

from otk.sheets._shared.calculus import gauss, project, sample

from .q13 import wronskian

PARAMS = {"k": 4.0}
ANSWER = -1.0
VARIANTS = [{"k": 2.0}, {"k": -6.0}, {"k": 1.0}]
TOL = 1e-8


def solve(k=4.0):
    return -k / 4


def check(k=4.0):
    xs = sample(1.0, 3.0)
    vs = [gauss(lambda t: t * (k / t) / wronskian(t), 1.0, x) for x in xs]
    return project(xs, vs, [lambda x: x * x, lambda x: 1.0])[0]
