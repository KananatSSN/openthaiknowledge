"""ข้อ 24 — g(f(x)) = log₉(3 · 9ˣ) = x + 1/2 and f(g(x)) = 9^(log₉ 3x) = 3x.

``check`` compares values with each option."""
from math import log

PARAMS = {'k': 3}
ANSWER = '2'
VARIANTS = [{'k': 1}]
_O = ((4, 0), (4, 0.5), (3, 1), (2, 3))


def solve(k=3):
    pair = (k + 1, round(log(k) / log(9), 9))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == pair) or 'ไม่มี'


def check(k=3):
    def f(x):
        return 3 ** (2 * x)

    def g(x):
        return log(k * x) / log(9)
    return ', '.join(str(i) for i, (m, c) in enumerate(_O, 1)
                     if all(abs(g(f(x)) + f(g(x)) - m * x - c) < 1e-9 for x in (0.5, 1, 2.5))) or 'ไม่มี'
