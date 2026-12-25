"""ข้อ 33 — |z₁ + z₂|² + |z₁ − z₂|² = 2(2 + 3) gives |z₁ + z₂|² = 9, so 3.

``squares`` are |z₁|² and |z₂|², and d = |z₁ − z₂|. ``check`` turns z₂ until the distance fits."""
import cmath
import math

PARAMS = {'squares': (2, 3), 'd': 1}
ANSWER = 3
VARIANTS = [{'d': 2}, {'squares': (9, 16), 'd': 5}, {'squares': (5, 5), 'd': 4}]


def solve(squares, d):
    return math.sqrt(2 * sum(squares) - d * d)


def check(squares, d):
    z, r = math.sqrt(squares[0]), math.sqrt(squares[1])
    lo, hi = 0.0, math.pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if abs(z - cmath.rect(r, t)) < d else (lo, t)
    return abs(z + cmath.rect(r, lo))
