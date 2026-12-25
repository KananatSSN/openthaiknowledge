"""ข้อ 5 — with u = −6x/(x − 1): g(x) = f(u) = (u + 3)/(u + 6) = (x + 1)/2, so g(a) = 2 gives a = 3, in [3, 5).

2 is ``v``. ``check`` undoes the two functions one after the other."""
from fractions import Fraction

PARAMS = {'v': 2}
ANSWER = 3
VARIANTS = [{'v': 3}, {'v': Fraction(5, 2)}, {'v': -1}]


def solve(v):
    return 2 * v - 1


def check(v):
    v = Fraction(v)
    u = (3 - 6 * v) / (v - 1)                             # f(u) = v
    assert (u + 3) / (u + 6) == v
    x = u / (u + 6)                                       # −6x = u(x − 1)
    assert -6 * x / (x - 1) == u
    return x
