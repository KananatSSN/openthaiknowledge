"""ข้อ 16 — ก f/g needs x ≥ 2, while h also allows x < −3; ข f + g starts at √5 (x = 2) and rises without end.

``check`` works out both domains and values of the sum."""
from math import sqrt

PARAMS = {'start': sqrt(5), 'left': False}
ANSWER = 'ข'
VARIANTS = [{'start': 0}, {'left': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(start=sqrt(5), left=False):
    # left: ก allows x < −3 as well
    return _label(left, abs(start - sqrt(2 + 3)) < 1e-12)


def check(start=sqrt(5), left=False):
    xs = [i / 4 for i in range(-80, 81)]
    ratio = [x for x in xs if x - 2 >= 0 and x + 3 > 0 or left and x < -3]
    h = [x for x in xs if x != -3 and (x - 2) / (x + 3) >= 0]
    sums = [sqrt(x - 2) + sqrt(x + 3) for x in (2 + k / 8 for k in range(4000))]
    return _label(ratio == h, abs(min(sums) - start) < 1e-12 and sums == sorted(sums))
