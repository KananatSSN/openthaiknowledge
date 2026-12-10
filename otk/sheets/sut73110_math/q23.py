"""ข้อ 23 — u(x) สำหรับ x²y″ + xy′ − y = k x^p (k = 21, p = 5/2) โดยการแปรผันตัวพารามิเตอร์.

g = k x^{p−2} and W = −2/x, so u′ = −y₂g/W = (k/2)x^{p−2} and u = k x^{p−1}/(2(p − 1)) = 7x^{3/2}. The answer is (coefficient, power) = (7, 3/2).
``check`` integrates u′ numerically from 1 and fits {x^{p−1}, 1}.
"""

from otk.sheets._shared.calculus import project, sample

from ._cauchy import u_of

PARAMS = {"k": 21.0, "p": 2.5}
ANSWER = (7.0, 1.5)
VARIANTS = [{"k": 6.0}, {"p": 3.0}, {"k": 10.0, "p": 4.0}]
TOL = 1e-8


def solve(k=21.0, p=2.5):
    return (k / (2 * (p - 1)), p - 1)


def check(k=21.0, p=2.5):
    xs = sample(1.0, 3.0)
    return (project(xs, [u_of(x, k, p) for x in xs], [lambda x: x ** (p - 1), lambda x: 1.0])[0], p - 1)
