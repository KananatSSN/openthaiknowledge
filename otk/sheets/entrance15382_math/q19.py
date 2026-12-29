"""ข้อ 19 — sine and cosine are both negative only in (π, 3π/2).

``check`` evaluates both along each interval."""
from math import cos, pi, sin

PARAMS = {'sine': -1, 'cosine': -1}             # the signs asked for
ANSWER = '3'
VARIANTS = [{'cosine': 1}]
_I = ((45, 135), (135, 225), (225, 270), (270, 315))


def solve(sine=-1, cosine=-1):
    a = {(1, 1): 0, (1, -1): 90, (-1, -1): 180, (-1, 1): 270}[sine, cosine]
    return ', '.join(str(i) for i, (p, q) in enumerate(_I, 1) if a <= p and q <= a + 90) or 'ไม่มี'


def check(sine=-1, cosine=-1):
    out = []
    for i, (p, q) in enumerate(_I, 1):
        ts = [(p + (q - p) * k / 200) * pi / 180 for k in range(1, 200)]
        if all(sin(t) * sine > 1e-9 and cos(t) * cosine > 1e-9 for t in ts):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
