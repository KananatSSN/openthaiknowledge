"""ข้อ 30 — The mirror images of A in BC and DE are √84 apart.

``check`` slides P and Q; s is the side 2."""
from fractions import Fraction
from cmath import rect
from math import radians

PARAMS = {'s': 2}
ANSWER = 84
VARIANTS = [{'s': 1}]


def solve(s=2):
    # the centre is 0 and the heights are in units of √3: A = (−s/2, s/2)
    ax, ay = Fraction(-s, 2), Fraction(s, 2)
    # the images of A in BC and DE lie s√3 and 2s√3 away, square to those sides
    ux, uy = ax - Fraction(3 * s, 2), ay - Fraction(s, 2)
    wx, wy = ax + 3 * s, ay - s
    return (wx - ux) ** 2 + 3 * (wy - uy) ** 2


def check(s=2):
    A, B, C, D, E = (rect(s, radians(120 + 60 * k)) for k in range(5))
    def least(f):
        low, high = 0.0, 1.0
        for _ in range(60):
            p, q = low + (high - low) / 3, high - (high - low) / 3
            low, high = (low, q) if f(p) < f(q) else (p, high)
        return f(low)
    def around(p, q):
        P, Q = B + (C - B) * p, D + (E - D) * q
        return abs(P - A) + abs(Q - P) + abs(A - Q)
    return round(least(lambda p: least(lambda q: around(p, q))) ** 2, 5)
