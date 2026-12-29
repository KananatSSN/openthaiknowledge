"""ข้อ 40 — the vertices (3, 2) and (−1, 2) are the foci: c = 2, a = 4 and b² = 12.

``check`` adds the distances from points of each option."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'total': 8}
ANSWER = '1'
VARIANTS = [{'total': 6}]
_O = ((3, 4, 48), (4, 3, 48), (3, 4, 64), (4, 3, 64))


def solve(total=8):
    a2 = total ** 2 / 4
    b2 = a2 - 4
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1) if r / p == a2 and r / q == b2) or 'ไม่มี'


def check(total=8):
    out = []
    for i, (p, q, r) in enumerate(_O, 1):
        pts = [(1 + sqrt(r / p) * cos(t * pi / 7), 2 + sqrt(r / q) * sin(t * pi / 7)) for t in range(14)]
        if all(abs(hypot(x - 3, y - 2) + hypot(x + 1, y - 2) - total) < 1e-9 for x, y in pts):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
