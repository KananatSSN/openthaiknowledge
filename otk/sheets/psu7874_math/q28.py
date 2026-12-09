"""ข้อ 28 — right of 2: (x³ − 3x² + 4)/(x² − 3x + 2) = (x − 2)(x + 1)/(x − 1) → 0, so f → 2; left of 2:
(x + 4)(x − 2)/((x − 2)(x + 1)) → 2, so f → 4 − 2 = 2. The limit is 2.

The answer is the limit. ``check`` evaluates close to 2 on both sides."""

from fractions import Fraction

PARAMS = {'rc': 2, 'lc': 4}
ANSWER = 2
VARIANTS = [{'rc': 5}, {'lc': 7}, {'rc': 0, 'lc': 2}]


def solve(rc=2, lc=4):
    right = rc + 0
    left = lc - Fraction(6, 3)
    if right != left:
        return None
    return int(right)


def check(rc=2, lc=4):
    fr = lambda x: rc + abs((x ** 3 - 3 * x * x + 4) / (x * x - 3 * x + 2))
    fl = lambda x: lc - (x * x + 2 * abs(x) - 8) / (x * x - 2 * x - abs(x - 2))
    a, b = fr(2 + 1e-7), fl(2 - 1e-7)
    if abs(a - b) > 1e-5:
        return None
    return int(round(a))
