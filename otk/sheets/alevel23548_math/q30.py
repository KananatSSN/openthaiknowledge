"""ข้อ 30 — 4k² = |12k + 9|: (2k + 3)² = 0 gives k = −3/2 and 4k² − 12k − 9 = 0 gives two more: 3 values.

``check`` samples the difference of the two sides for sign changes and for zeros; c is the constant inside |12x + c|."""
from math import sqrt

PARAMS = {'c': 9}
ANSWER = 3
VARIANTS = [{'c': 5}]


def solve(c=9):
    found = set()
    for s in (1, -1):
        # 4k² = s(12k + c), kept when s(12k + c) ≥ 0
        disc = 144 + 16 * s * c
        if disc >= 0:
            for t in (1, -1):
                k = (12 * s + t * sqrt(disc)) / 8
                if s * (12 * k + c) >= 0:
                    found.add(round(k, 9))
    return len(found)


def check(c=9):
    def gap(k):
        # in units of 1/100
        return 4 * k * k - 100 * abs(12 * k + 100 * c)
    values = [gap(k) for k in range(-2000, 2001)]
    zeros = values.count(0)
    return zeros + sum(a * b < 0 for a, b in zip(values, values[1:]))
