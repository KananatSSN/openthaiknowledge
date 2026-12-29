"""ข้อ 10 — for x ≥ 0 the quotient less 2 is x/(x − 1); for x < 0 it is 5x/(−x − 1): S = (−1, 0] ∪ (1, ∞).

Adding 2 moves (−1, 0] to (1, 2], still inside S, so no such x exists.

``check`` tests S and S + 2 on a fine grid."""
from fractions import Fraction as F

PARAMS = {'shift': 2}
ANSWER = 'ก'
VARIANTS = [{'shift': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(shift=2):
    # (−1, 0] + shift must stay inside (−1, 0] ∪ (1, ∞)
    return _label(True, shift < 2)


def check(shift=2):
    def in_s(x):
        return abs(x) != 1 and (3 * x - 2) / (abs(x) - 1) >= 2
    xs = [F(i, 20) for i in range(-200, 201)]
    return _label(all(in_s(x) == (-1 < x <= 0 or x > 1) for x in xs), any(in_s(x) and not in_s(x + shift) for x in xs))
