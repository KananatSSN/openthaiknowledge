"""ข้อ 7 — 3g′(x) = 3x² + 1, so g(x) = x³/3 + x/3 + g(0); integrate from 0 to 1.

``check`` adds up g′ and then g in small steps (Simpson)."""
from fractions import Fraction as F

PARAMS = {'m': 3, 'p': 3, 'q': 1, 'g0': 1}
ANSWER = 1.25
VARIANTS = [{'g0': 2}, {'m': 2, 'p': 6, 'q': 4}]


def solve(m=3, p=3, q=1, g0=1):
    return F(p, 12 * m) + F(q, 2 * m) + g0


def check(m=3, p=3, q=1, g0=1):
    def simpson(f, b, n=8):
        h = F(b) / n
        return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(i * h) for i in range(n + 1))
    return simpson(lambda x: g0 + simpson(lambda t: (p * t * t + q) / F(m), x), 1)
