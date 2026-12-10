"""ข้อ 5 — sin A = a/c = 1/3, so with c = 3, a = 1 and b = √(9 − 1) = 2√2: b = 2√2 a.

The answer is b/a. ``solve`` uses Pythagoras; ``check`` uses b/a = cot A from the angle itself."""

import math

PARAMS = {'p': 1, 'q': 3}
ANSWER = 2 * math.sqrt(2)
VARIANTS = [{'p': 2}, {'p': 3, 'q': 5}, {'p': 1, 'q': 2}]


def solve(p=1, q=3):
    return math.sqrt(q * q - p * p) / p


def check(p=1, q=3):
    return 1 / math.tan(math.asin(p / q))
