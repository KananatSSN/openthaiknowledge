"""ข้อ 16 — both absolute values vanish only for 0 ≤ x ≤ 3, so the ends are (0, 2) and (3, 0); y = 2 − (2/9)x² has latus rectum
9/2.

The line is px + qy = r and 3 is ``u``. ``check`` finds the ends by sampling the condition."""
import math
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3, 'r': 6, 'u': 3}
ANSWER = Fraction(9, 2)
VARIANTS = [{'u': 5}, {'p': 1, 'q': 4}, {'p': -3, 'q': 2, 'r': 8, 'u': 6}]


def solve(p, q, r, u):
    return abs(Fraction(u * q, p))                       # u² over the drop pu/q


def check(p, q, r, u):
    good = [k / 100 for k in range(-1000, 1001)
            if abs(abs(math.sqrt((k / 100) ** 2) - k / 100) + abs(u - k / 100 - abs(k / 100 - u))) < 1e-9]
    x0, x1 = min(good), max(good)
    y0, y1 = (r - p * x0) / q, (r - p * x1) / q
    a = (y1 - y0) / (x1 ** 2 - x0 ** 2)                  # y = ax² + c through both ends
    return 1 / abs(a)
