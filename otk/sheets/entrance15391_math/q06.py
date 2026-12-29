"""ข้อ 6 — A is x < −1 or x > 2/3, B is [−1/2, 7/2]; 2/3 is not in A, so B − A = [−1/2, 2/3].

``check`` tests membership on a grid of twelfths."""
from fractions import Fraction as F

PARAMS = {'strict': True}                       # 3x² + x − 2 > 0, or ≥ 0
ANSWER = '(2)'
VARIANTS = [{'strict': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(strict=True):
    return _label(not strict, strict)


def check(strict=True):
    G = [F(k, 12) for k in range(-60, 61)]

    def in_a(x):
        v = 3 * x * x + x - 2
        return v > 0 or (v == 0 and not strict)

    def in_b(x):
        return abs(3 - 2 * x) <= 4
    lo, hi = F(-1, 2), F(2, 3)
    return _label(all((in_b(x) and not in_a(x)) == (lo <= x < hi) for x in G),
                  all((in_a(x) or not in_b(x)) == (x < lo or x > hi) for x in G))
