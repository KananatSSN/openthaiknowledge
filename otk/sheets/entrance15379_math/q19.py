"""ข้อ 19 — (1 ∓ sin x)/cos x > 0 just needs cos x > 0.

``check`` evaluates both at whole degrees."""
from math import cos, pi, sin

PARAMS = {'sign': 1}
ANSWER = '4'
VARIANTS = [{'sign': -1}]
_I = (((0, 180),), ((90, 270),), ((0, 90), (180, 270)), ((0, 90), (270, 360)))


def solve(sign=1):
    want = ((0, 90), (270, 360)) if sign > 0 else ((90, 270),)
    return ', '.join(str(i) for i, parts in enumerate(_I, 1) if parts == want)


def check(sign=1):
    good = set()
    for d in range(1, 360):
        if d in (90, 180, 270):
            continue
        t = d * pi / 180
        if all(sign * v > 0 for v in (1 / cos(t) - sin(t) / cos(t), 1 / cos(t) + sin(t) / cos(t))):
            good.add(d)
    return ', '.join(str(i) for i, parts in enumerate(_I, 1)
                     if good == {d for a, b in parts for d in range(a + 1, b) if d not in (90, 180, 270)})
