"""ข้อ 15 — ก x² must be more than 1; ข y² = 1 + 1/|x|, not (1 + x)/x, when x is negative.

``check`` tests points, x on both sides of 0."""
from math import sqrt

PARAMS = {'bars': False}                        # True: (1 + |x|)/|x| under the root in ข
ANSWER = 'ก'
VARIANTS = [{'bars': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(bars=False):
    return _label(True, bars)


def check(bars=False):
    xs = [k / 8 for k in range(-40, 41)]
    domain = [x for x in xs if x * x != 1 and 1 / (x * x - 1) >= 0]
    first = domain == [x for x in xs if x < -1 or x > 1]
    second = True
    for x in xs:
        if x == 0:
            continue
        true = {y for y in (sqrt(1 + 1 / abs(x)), -sqrt(1 + 1 / abs(x))) if abs(1 / (y * y - 1) - abs(x)) < 1e-9}
        v = (1 + abs(x)) / abs(x) if bars else (1 + x) / x
        said = {sqrt(v), -sqrt(v)} if v >= 0 else set()
        second = second and {round(y, 9) for y in true} == {round(y, 9) for y in said}
    return _label(first, second)
