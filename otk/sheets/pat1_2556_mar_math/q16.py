"""ข้อ 16 — 3b = 5c and b + c = 16: b = 10, c = 6. cos A = (100 + 36 − 196)/120 = −½, A = 120°, sin 240° = −√3/2.

``a`` and ``perimeter`` are the 14 and 30; 3 sin B = 5 sin C. ``check`` finds A by bisection."""
import math

PARAMS = {'a': 14, 'perimeter': 30}
ANSWER = -math.sqrt(3) / 2
TOL = 1e-7
VARIANTS = [{'a': 8, 'perimeter': 24}, {'a': 5, 'perimeter': 21}, {'a': 7, 'perimeter': 16}]


def solve(a, perimeter):
    c = 3 * (perimeter - a) / 8
    b = 5 * c / 3
    cos = (b * b + c * c - a * a) / (2 * b * c)
    return 2 * cos * math.sqrt(1 - cos * cos)


def check(a, perimeter):
    c = (perimeter - a) / (1 + 5 / 3)
    b = perimeter - a - c
    lo, hi = 0.0, math.pi
    for _ in range(100):
        A = (lo + hi) / 2
        lo, hi = (A, hi) if math.dist((b * math.cos(A), b * math.sin(A)), (c, 0)) < a else (lo, A)
    return math.sin(2 * lo)
