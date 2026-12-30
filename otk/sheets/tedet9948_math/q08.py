"""ข้อ 8 — The overlap is a quarter of the square for every turn.

``check`` measures the overlap on a fine grid; s is the 12 cm."""
from fractions import Fraction
from math import cos, sin

PARAMS = {'s': 12}
ANSWER = 36
VARIANTS = [{'s': 8}]


def solve(s=12):
    return Fraction(s * s, 4)


def check(s=12):
    m = 400
    out = set()
    for turn in (0.3, 0.7):
        c, d = cos(turn), sin(turn)
        n = 0
        for i in range(m):
            for j in range(m):
                x, y = (i + 0.5) / m - 0.5, (j + 0.5) / m - 0.5
                n += c * x + d * y > 0 and c * y - d * x > 0
        out.add(round(n / m / m * s * s, 1))
    return out.pop() if len(out) == 1 else None

