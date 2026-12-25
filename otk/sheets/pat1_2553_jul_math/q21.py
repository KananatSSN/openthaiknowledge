"""ข้อ 21 — the mean is 72, Σx² = 5(660 + 72²) = 29220. With 60 more: 32820/6 − 70² = 570, a fall of 90.

``total``, ``var`` and ``new`` are the 360, 660 and 60. The answer is the change. ``check`` builds five gifts."""
import math
from fractions import Fraction

PARAMS = {'total': 360, 'var': 660, 'new': 60}
ANSWER = -90
VARIANTS = [{'new': 72}, {'new': 132}, {'total': 100, 'var': 40, 'new': 50}]


def solve(total, var, new):
    square = 5 * var + Fraction(total * total, 5) + new * new
    return square / 6 - Fraction(total + new, 6) ** 2 - var


def check(total, var, new):
    m, d = total / 5, math.sqrt(5 * var / 4)
    data = [m, m + d, m + d, m - d, m - d]
    spread = lambda v: sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v)
    return spread(data + [new]) - spread(data)
