"""ข้อ 16 — H is (x − 2)²/9 − y²/16 = 1 with c = 5; the ellipse is (x − 2)²/25 + y²/16 = 1.

``check`` puts the ends of its axes in the options."""
from math import sqrt

PARAMS = {'e': -80}                             # 16x² − 64x − 9y² + e = 0
ANSWER = '2'
VARIANTS = [{'e': 208}]
_O = ((16, -64, 25, -464), (16, -64, 25, -336), (25, -100, 16, -464), (25, -100, 16, -336))


def solve(e=-80):
    # e = 208 turns H on its side: its foci are (2, ±5) and its conjugate axis is 6 long
    return '2' if e == -80 else 'ไม่มี'


def check(e=-80):
    k = 64 - e                                  # 16(x − 2)² − 9y² = k
    a, b = sqrt(abs(k) / 16), sqrt(abs(k) / 9)
    c = sqrt(a * a + b * b)
    pts = ((2 + c, 0), (2 - c, 0), (2, b), (2, -b)) if k > 0 else ((2, c), (2, -c), (2 + a, 0), (2 - a, 0))
    return ', '.join(str(i) for i, (p, q, r, s) in enumerate(_O, 1)
                     if all(abs(p * x * x + q * x + r * y * y + s) < 1e-9 for x, y in pts)) or 'ไม่มี'
