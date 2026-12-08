"""ข้อ 18–21 — ทรงตันในอัฐภาคที่หนึ่งใต้ระนาบ p x + q y + z = c (p = 6, q = 3, c = 6). ข้อ 18: รอยตัดกับระนาบ xy.

z = 0 gives y = (c − p x)/q = 2 − 2x. The answer is (intercept, slope) = (2, −2). ``check`` solves the
plane for y at two points of z = 0 (bisection) and fits the line.
"""

PARAMS = {"p": 6.0, "q": 3.0, "c": 6.0}
ANSWER = (2.0, -2.0)
VARIANTS = [{"p": 2.0}, {"q": 1.0}, {"c": 12.0}]
TOL = 1e-9


def solve(p=6.0, q=3.0, c=6.0):
    return (c / q, -p / q)


def _y_on_trace(p, q, c, x):
    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if p * x + q * mid - c < 0 else (lo, mid)
    return (lo + hi) / 2


def check(p=6.0, q=3.0, c=6.0):
    y0, y1 = _y_on_trace(p, q, c, 0.0), _y_on_trace(p, q, c, 1.0)
    return (y0, y1 - y0)
