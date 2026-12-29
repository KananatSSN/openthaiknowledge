"""ข้อ 25 — f′(1) = 0 gives c = 3, and f′ = 3(x + 3)(x − 1) < 0 on (−3, 1).

``check`` compares values of f in small steps."""
from fractions import Fraction as F

PARAMS = {'at': 1}
ANSWER = '(-3, 1)'
VARIANTS = [{'at': 3}, {'at': -1}]


def solve(at=1):
    other = F(-3, at)                           # the product of the roots of 3x² + 2cx − 9
    return f'({min(at, other)}, {max(at, other)})'


def check(at=1):
    c = next(F(k, 6) for k in range(-300, 301) if 3 * at * at + 2 * F(k, 6) * at - 9 == 0)

    def f(x):
        return x ** 3 + c * x * x - 9 * x
    down = [k for k in range(-160, 160) if f(F(k + 1, 16)) < f(F(k, 16))]
    return f'({F(down[0], 16)}, {F(down[-1] + 1, 16)})'
