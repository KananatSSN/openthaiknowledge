"""ข้อ 20 — log(1 − x²) < 0 for 0 < |x| < 1, so 4ˣ < 2 and x < 1/2: (−1, 0) ∪ (0, 1/2).

``check`` tests fine steps of x and reads the ends off."""
from math import log

PARAMS = {'k': 2}
ANSWER = '(-1, 0) ∪ (0, 0.5)'
VARIANTS = [{'k': 2 ** 0.5}, {'k': 1}]


def solve(k=2):
    end = log(k) / log(4)
    return f'(-1, 0) ∪ (0, {round(end, 6):g})' if end > 1e-9 else '(-1, 0)'


def check(k=2):
    n = 1000
    xs = [i / n for i in range(-n + 1, n) if (4 ** (i / n) - k) * log(1 - (i / n) ** 2) > 1e-12]
    left, right = [x for x in xs if x < 0], [x for x in xs if x > 0]
    assert abs(left[0] + 1) < 0.0011 and abs(left[-1]) < 0.0011
    return f'(-1, 0) ∪ (0, {right[-1] + 1 / n:g})' if right else '(-1, 0)'
