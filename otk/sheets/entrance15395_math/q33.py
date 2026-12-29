"""ข้อ 33 — 3x + 2y = 0 meets x + 2y = 7 at C(−7/2, 21/4); OC · AB = 14 + 21/2 = 49/2.

``check`` moves along AB until the angle at O is right."""
from math import hypot

PARAMS = {'bx': -1, 'by': 4}
ANSWER = '2'
VARIANTS = [{'bx': 1, 'by': 6}]


def _list(b, c):
    ab = (b[0] - 3, b[1] - 2)
    t = (abs(c[0] * b[0] + c[1] * b[1] - 35 / 2) < 1e-9, abs(c[0] * ab[0] + c[1] * ab[1] - 49 / 2) < 1e-9,
         hypot(*ab) > hypot(c[0] - 3, c[1] - 2), hypot(3, 2) > hypot(*c))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'


def solve(bx=-1, by=4):
    dx, dy = bx - 3, by - 2
    s = -13 / (3 * dx + 2 * dy)
    return _list((bx, by), (3 + s * dx, 2 + s * dy))


def check(bx=-1, by=4):
    def g(s):
        return 3 * (3 + s * (bx - 3)) + 2 * (2 + s * (by - 2))
    lo, hi = -100.0, 100.0
    if g(lo) > g(hi):
        lo, hi = hi, lo
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) < 0 else (lo, m)
    return _list((bx, by), (3 + lo * (bx - 3), 2 + lo * (by - 2)))
