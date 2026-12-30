"""ข้อ 27 — k = √2 − 1 = tan 22.5°, and AB = 20 tan 22.5° = 20k.

``check`` finds k by bisection and measures; r is the 10."""
from cmath import rect
from math import pi

PARAMS = {'r': 10}
ANSWER = 20
VARIANTS = [{'r': 6}]


def solve(r=10):
    return 2 * r


def check(r=10):
    lo, hi = 0.0, 1.0
    for _ in range(100):
        k = (lo + hi) / 2
        A = complex(r, r * k) * rect(1, pi / 4)
        lo, hi = (k, hi) if A.imag < r else (lo, k)
    return round(abs(A - complex(r, r * k)) / k, 6)

