"""ข้อ 16 — (3ˣ − 1)² = 0, so x = 0.

``check`` finds the lowest point of the curve, which touches the axis."""
from math import log

PARAMS = {'k': 2, 'c': 1}                       # 9ˣ − 3^(x + log₃ k) = −c
ANSWER = '2'
VARIANTS = [{'k': 10, 'c': 25}, {'k': 0.2, 'c': 0.01}]
_O = ((-3, -1), (-1, 1), (1, 2), (2, 3))


def solve(k=2, c=1):
    x = log(k / 2, 3)
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < x < b)


def check(k=2, c=1):
    def f(x):
        return 9 ** x - 3 ** (x + log(k, 3)) + c
    x = min((i / 1000 for i in range(-4000, 4001)), key=f)
    assert abs(f(x)) < 1e-4
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < x < b)
