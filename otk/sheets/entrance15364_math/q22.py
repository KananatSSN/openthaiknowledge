"""ข้อ 22 — the corners give 2x + 3y the values 1,000, 900 and, at (420, 160), 1,320; so a = 25.

``check`` scans the region in steps of 10."""
from fractions import Fraction as F

PARAMS = {'best': 33000, 'cap': 1000}
ANSWER = 25
VARIANTS = [{'best': 26400}, {'cap': 900}]


def solve(best=33000, cap=1000):
    x = F(3 * cap - 900, 5)
    corners = ((F(cap, 2), 0), (0, 300), (x, cap - 2 * x))
    return F(best) / max(2 * p + 3 * q for p, q in corners)


def check(best=33000, cap=1000):
    top = max(2 * x + 3 * y for x in range(0, 1001, 10) for y in range(0, 301, 10) if 2 * x + y <= cap and x + 3 * y <= 900)
    return F(best, top)
