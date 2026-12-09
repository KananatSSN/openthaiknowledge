"""ข้อ 14 — พื้นที่แรเงา: under y = x² from x = −a to 0 (a = 1), and between y = x (above) and y = x² from 0 to 1:
a³/3 + 1/6 = 1/2. The answer is 1/2. ``check`` integrates both pieces by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1.0}
ANSWER = 0.5
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-10


def solve(a=1.0):
    return a ** 3 / 3 + 1 / 6


def check(a=1.0):
    return gauss(lambda x: x * x, -a, 0.0) + gauss(lambda x: x - x * x, 0.0, 1.0)
