"""ข้อ 18 — the ellipse has centre (1, 2) and foci √5 away; 16/5 − 9/b² = 1 gives b² = 45/11 and c² = 100/11.

``check`` finds the focus distance by halving on the difference of distances."""
from math import hypot, sqrt

PARAMS = {'pt': (5, 5)}
ANSWER = '1, 2, 9.0909'
VARIANTS = [{'pt': (4, 4)}, {'pt': (5, 6)}]


def solve(pt=(5, 5)):
    # 4(x − 1)² + 9(y − 2)² = 36
    a2 = 9 - 4
    b2 = (pt[1] - 2) ** 2 / ((pt[0] - 1) ** 2 / a2 - 1)
    return f'1, 2, {a2 + b2:.4f}'


def check(pt=(5, 5)):
    a = sqrt(5)
    lo, hi = a, 1000.0
    for _ in range(200):
        c = (lo + hi) / 2
        gap = hypot(pt[0] - 1 + c, pt[1] - 2) - hypot(pt[0] - 1 - c, pt[1] - 2)
        lo, hi = (c, hi) if gap < 2 * a else (lo, c)
    return f'1, 2, {lo * lo:.4f}'
