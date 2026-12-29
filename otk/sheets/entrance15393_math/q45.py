"""ข้อ 45 — Dividing by 5^(n − 1) leaves 5² = 25.

``check`` puts in a large n."""
from fractions import Fraction as F

PARAMS = {'b': 5}
ANSWER = 25
VARIANTS = [{'b': 7}]


def solve(b=5):
    return b * b


def check(b=5):
    n = 200
    return float(F(b ** (n + 1) + 3 ** (n - 1), 2 ** (n + 1) + b ** (n - 1)))
