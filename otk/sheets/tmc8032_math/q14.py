"""ข้อ 14 — For x > 0 the difference log₂ x − x²/8 is highest near x = 2.4 where it is positive, so two roots; with −x there are 4.

``check`` counts sign changes; k is the 8."""
from math import log, log2

PARAMS = {'k': 8}
ANSWER = 4
VARIANTS = [{'k': 3}]


def solve(k=8):
    # the top is at x² = k/(2 ln 2)
    top = log2(k / (2 * log(2))) / 2 - 1 / (2 * log(2))
    return 4 if top > 0 else 0


def check(k=8):
    v = [log2(j / 100 + 0.003) - (j / 100 + 0.003) ** 2 / k for j in range(3000)]
    return 2 * sum(a * b < 0 for a, b in zip(v, v[1:]))
