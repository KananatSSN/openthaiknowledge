"""ข้อ 13 — Divide by √3: (2√2 + 1)/(√2 − 1) = (2√2 + 1)(√2 + 1) = 5 + 3√2.

``check`` looks for the whole numbers; m is the 2 in front of √6 and the answer is (5, 3)."""
from math import sqrt

PARAMS = {'m': 2}
ANSWER = (5, 3)
VARIANTS = [{'m': 3}]


def solve(m=2):
    return (2 * m + 1, m + 1)


def check(m=2):
    value = (m * sqrt(6) + sqrt(3)) / (sqrt(6) - sqrt(3))
    for a in range(1, 30):
        for b in range(1, 30):
            if abs(a + b * sqrt(2) - value) < 1e-9:
                return (a, b)

