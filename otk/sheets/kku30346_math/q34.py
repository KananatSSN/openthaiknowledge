"""ข้อ 34 — the top cut at 1/5 of the height is a similar pyramid with ratio 1/5: volumes 1 : 125.

The answer is the second term of 1 : n. ``check`` integrates the square cross-sections."""

PARAMS = {'k': 5, 'base': 100}
ANSWER = 125
VARIANTS = [{'k': 2}, {'k': 10}, {'k': 3, 'base': 36}]


def solve(k=5, base=100):
    return k ** 3


def check(k=5, base=100):
    n = 20000
    h = 1.0
    vol = lambda top: sum(base * ((i + 0.5) / n * top) ** 2 * (top / n) for i in range(n))
    return round(vol(h) / vol(h / k))
