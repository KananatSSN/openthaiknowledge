"""ข้อ 23 — y = 9 − (x − 3)² (through (1, 5)), crossing the x-axis at 0 and 6. The cap has area (2/3)·6·9 = 36.

Vertex (h, k) with k > 0, through P. ``check`` integrates the part above the x-axis by Simpson's rule."""
import math
from fractions import Fraction

PARAMS = {'h': 3, 'k': 9, 'P': (1, 5)}
ANSWER = 36
TOL = 1e-6
VARIANTS = [{'h': 0, 'k': 4, 'P': (1, 3)}, {'h': 2, 'k': 8, 'P': (0, 0)}, {'h': 1, 'k': 2, 'P': (3, 0)}]


def solve(h=3, k=9, P=(1, 5)):
    a = Fraction(P[1] - k, (P[0] - h) ** 2)
    if a >= 0 or k <= 0:
        return None
    return Fraction(4, 3) * k * math.sqrt(k / -a)


def check(h=3, k=9, P=(1, 5)):
    a = (P[1] - k) / (P[0] - h) ** 2
    f = lambda x: max(0.0, k + a * (x - h) ** 2)
    R = math.sqrt(k / -a) + 1
    n = 200000
    lo, w = h - R, 2 * R / n
    s = f(lo) + f(lo + 2 * R) + sum((4 if i % 2 else 2) * f(lo + i * w) for i in range(1, n))
    return s * w / 3
