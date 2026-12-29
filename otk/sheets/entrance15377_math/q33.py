"""ข้อ 33 — 53.5 = 49.5 + 10(n/2 − 70)/15 gives n/2 = 76.

``check`` tries every n."""
from fractions import Fraction as F

PARAMS = {'med': 53.5, 'below': 70, 'upto': 85}
ANSWER = 152
VARIANTS = [{'upto': 90}, {'med': 57.5}]


def solve(med=53.5, below=70, upto=85):
    return 2 * (below + (med - 49.5) / 10 * (upto - below))


def check(med=53.5, below=70, upto=85):
    return next(n for n in range(2 * below, 2 * upto + 1)
                if F(99, 2) + F(10 * (F(n, 2) - below), upto - below) == F(med))
