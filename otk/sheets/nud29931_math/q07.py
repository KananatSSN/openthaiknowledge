"""ข้อ 7 — a² = 324, b³ = 27, c⁴ = 16 with positive roots a = 18, b = 3, c = 2: a − b^c = 18 − 9 = 9 (option 2).

The answer is a − b^c. ``solve`` takes integer roots; ``check`` searches 1…100.
"""

from math import isqrt

PARAMS = {"A": 324, "B": 27, "C": 16}
ANSWER = 9
VARIANTS = [{"A": 400}, {"B": 8}, {"C": 81}]


def solve(A=324, B=27, C=16):
    a = isqrt(A)
    b = round(B ** (1 / 3))
    c = isqrt(isqrt(C))
    return a - b ** c


def check(A=324, B=27, C=16):
    a = next(x for x in range(1, 101) if x * x == A)
    b = next(x for x in range(1, 101) if x ** 3 == B)
    c = next(x for x in range(1, 101) if x ** 4 == C)
    return a - b ** c
