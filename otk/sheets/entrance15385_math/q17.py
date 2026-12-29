"""ข้อ 17 — |a| = |b|, so c is along ±(a + b) = ±(3, 1).

``check`` compares the angles that each option makes."""
from math import atan2, pi

PARAMS = {'b': (1, 2)}
ANSWER = '3'
VARIANTS = [{'b': (-1, -2)}]
_O = ((1, -3), (1, 3), (3, 1), (3, -1))


def solve(b=(1, 2)):
    s = 2 + b[0], -1 + b[1]
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if x * s[1] == y * s[0]) or 'ไม่มี'


def check(b=(1, 2)):
    def angle(p, q):
        t = abs(atan2(p[1], p[0]) - atan2(q[1], q[0]))
        return min(t, 2 * pi - t)
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1)
                     if all(abs(angle(c, (2, -1)) - angle(c, b)) < 1e-9 for c in ((x, y), (-x, -y)))) or 'ไม่มี'
