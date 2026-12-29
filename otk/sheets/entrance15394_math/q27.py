"""ข้อ 27 — n − 1 = n/2 gives n = 2, and 2a = √a gives a = 1/4: f(4) = 4.

``check`` searches for a and n."""
from math import sqrt

PARAMS = {'x': 4}
ANSWER = 4
VARIANTS = [{'x': 6}]


def solve(x=4):
    return x * x / 4


def check(x=4):
    r = [(k / 64, n) for k in range(1, 641) for n in range(2, 13, 2)
         if all(abs(n * k / 64 * t ** (n - 1) - sqrt(k / 64 * t ** n)) < 1e-9 for t in (0.5, 1, 2, 3))]
    return r[0][0] * x ** r[0][1] if len(r) == 1 else None
