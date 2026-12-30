"""ข้อ 2 — 2a² = 18; a = 3 gives y = x − 7, which misses the second quadrant.

``check`` looks for points of the lines; c is the 21."""
from math import isqrt

PARAMS = {'c': 21}
ANSWER = 3
VARIANTS = [{'c': 35}]


def solve(c=21):
    return isqrt((c - 3) // 2)


def check(c=21):
    out = []
    for a in range(-20, 21):
        if a and 3 * (a * a + 1) - a * a == c:
            if not any((3 * x - c) / a > 0 for x in range(-300, 0)):
                out.append(a)
    return out[0] if len(out) == 1 else None

