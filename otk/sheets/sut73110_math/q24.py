"""ข้อ 24 — v(x) ในข้อ 23: v′ = y₁g/W = −(k/2)x^p, v = −k x^{p+1}/(2(p + 1)) = −3x^{7/2}.

The answer is (coefficient, power) = (−3, 7/2). ``check`` integrates v′ from 1 and fits {x^{p+1}, 1}.
"""

from otk.sheets._shared.calculus import project, sample

from ._cauchy import v_of

PARAMS = {"k": 21.0, "p": 2.5}
ANSWER = (-3.0, 3.5)
VARIANTS = [{"k": 6.0}, {"p": 3.0}, {"k": 10.0, "p": 4.0}]
TOL = 1e-8


def solve(k=21.0, p=2.5):
    return (-k / (2 * (p + 1)), p + 1)


def check(k=21.0, p=2.5):
    xs = sample(1.0, 3.0)
    return (project(xs, [v_of(x, k, p) for x in xs], [lambda x: x ** (p + 1), lambda x: 1.0])[0], p + 1)
