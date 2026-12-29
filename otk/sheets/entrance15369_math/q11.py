"""ข้อ 11 — ก D_r = [−3, 3] and D_s is |x| > 3; ข 0 is in R_r, so the union is [0, ∞).

``check`` samples both relations."""
from math import sqrt

PARAMS = {'closed': False}                      # ข with [0, ∞) in place of (0, ∞)
ANSWER = 'ก'
VARIANTS = [{'closed': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(closed=False):
    return _label(True, closed)


def check(closed=False):
    xs = [k / 100 for k in range(-1000, 1001)]
    dr = {x for x in xs if 9 - x * x >= 0}
    ds = {x for x in xs if x * x - 9 > 0}
    ys = [k / 10 for k in range(-50, 51)]
    # y is reached by r when x² = 9 − y² has a root, by s when x² = 9 + 1/y² (y > 0)
    got = {y for y in ys if (y >= 0 and 9 - y * y >= 0) or (y > 0 and sqrt(9 + 1 / y ** 2) > 3)}
    said = {y for y in ys if y > 0 or (closed and y == 0)}
    return _label(not dr & ds, got == said)
