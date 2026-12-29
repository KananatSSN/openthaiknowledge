"""ข้อ 12 — The geometric series has ratio 5ˣ/(1 + 5ˣ) and sum 1 + 5ˣ = 26/25, so x = −2.

``check`` bisects on partial sums of the series."""
import math

PARAMS = {'b': 5, 'num': 26, 'den': 25}
ANSWER = -2
VARIANTS = [{'num': 6, 'den': 5}, {'num': 6, 'den': 1}, {'b': 3, 'num': 10, 'den': 9}]


def solve(b=5, num=26, den=25):
    return math.log((num - den) / den, b)


def check(b=5, num=26, den=25):
    def total(x):
        r, s, term = b ** x / (1 + b ** x), 0.0, 1.0
        while term > 1e-17:
            s, term = s + term, term * r
        return s

    lo, hi = -5.0, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if total(mid) < num / den else (lo, mid)
    return (lo + hi) / 2
