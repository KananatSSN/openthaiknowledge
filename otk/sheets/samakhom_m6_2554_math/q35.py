"""ข้อ 35 — H is where the secant crosses the chord of contact: x = r²/h, up to the points of contact, |y| ≤ −r√(h² − r²)/h.

The answer is (x, greatest |y|) for ``r`` = 3 and ``h`` = −5; the greatest |y| belongs to the tangent, where A = B. ``check`` finds H on
many lines through P."""
import math
from fractions import Fraction

PARAMS = {'r': 3, 'h': -5}
ANSWER = (Fraction(-9, 5), Fraction(12, 5))
VARIANTS = [{'r': 5, 'h': -13}, {'r': 4}, {'r': 8, 'h': -17}]


def solve(r, h):
    return Fraction(r * r, h), Fraction(-r * math.isqrt(h * h - r * r), h)


def check(r, h):
    top = math.asin(r / -h)
    H = []
    for k in range(101):
        t = top * k / 100
        # |P + s(cos t, sin t)| = r
        half, rest = -h * math.cos(t), h * h - r * r
        d = math.sqrt(max(half * half - rest, 0))
        s = 2 / (1 / (half - d) + 1 / (half + d))
        H.append((h + s * math.cos(t), s * math.sin(t)))
    assert max(x for x, _ in H) - min(x for x, _ in H) < 1e-9
    return H[0][0], max(y for _, y in H)
