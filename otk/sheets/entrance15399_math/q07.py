"""ข้อ 7 — The corner on y = 2x at distance 5 is (√5, 2√5), its image is (−√5, 2√5) and the top is (0, 4√5).

``check`` measures the sides of the options."""
from math import hypot, sqrt

PARAMS = {'m': 2}                               # y = mx
ANSWER = '1'
VARIANTS = [{'m': 0.75}]
_r = sqrt(5)
_O = (((-_r, 2 * _r), (_r, 2 * _r), (0, 4 * _r)), ((-_r, 2 * _r), (_r, 2 * _r), (0, sqrt(30) + 2 * _r)),
      ((-5, 10), (5, 10), (0, 20)), ((-_r, 2 * _r), (_r, 2 * _r), (4 * _r, 0)))


def solve(m=2):
    x = 5 / sqrt(1 + m * m)
    want = ((-x, m * x), (x, m * x), (0, 2 * m * x))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(abs(a - b) < 1e-9 for p, q in zip(o, want) for a, b in zip(p, q))) or 'ไม่มี'


def check(m=2):
    ok = []
    for i, (a, b, top) in enumerate(_O, 1):
        ring = ((0, 0), a, top, b, (0, 0))
        if all(abs(hypot(p[0] - q[0], p[1] - q[1]) - 5) < 1e-9 for p, q in zip(ring, ring[1:])) and top[0] == 0 \
                and any(abs(y - m * x) < 1e-9 for x, y in (a, b)):
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
