"""ข้อ 1 — 8/(x − 1) = 2/(4x − 1) gives 32x − 8 = 2x − 2, x = 1/5.

``check`` tries fractions in the two compositions."""
from fractions import Fraction as F

PARAMS = {'a': 4}
ANSWER = 0.2
VARIANTS = [{'a': 2}, {'a': 3}]


def solve(a=4):
    # 2a/(x − 1) = 2/(ax − 1)
    return F(a - 1, a * a - 1)


def check(a=4):
    def f(x):
        return a * x

    def g(x):
        return F(2) / (x - 1)
    out, = {x for d in range(1, 13) for x in (F(k, d) for k in range(-40, 41)) if x != 1 and a * x != 1 and f(g(x)) == g(f(x))}
    return out
