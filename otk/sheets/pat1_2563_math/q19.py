"""ข้อ 19 — with u = 2ᵃ and v = log₂ b: u = 2v − 2 and 3u = 4v give v = 3, u = 4, so a = 2, b = 8 and a² + b² = 68.

``r`` is the ½ on the right of the first equation. ``check`` takes u from the second equation and bisects the first for v."""
import math
from fractions import Fraction

PARAMS = {'r': Fraction(1, 2)}
ANSWER = 68
VARIANTS = [{'r': Fraction(1, 4)}, {'r': Fraction(1, 3)}, {'r': 1}]


def solve(r):
    v = 12 * r / Fraction(6 * r - 1)
    return math.log2(4 * v / 3) ** 2 + 4 ** float(v)


def check(r):
    r = float(r)

    def u_of(v):                                         # (3 + v)/(u + 4) = v/u, by bisection
        lo, hi = 1e-9, 1e4
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if (3 + v) * m < v * (m + 4) else (lo, m)
        return lo
    lo, hi = 2 + 1e-9, 1e3                               # (u − v)/(2v − 4) falls from +∞ here
    for _ in range(80):
        v = (lo + hi) / 2
        lo, hi = (v, hi) if (u_of(v) - v) / (2 * v - 4) > r else (lo, v)
    return math.log2(u_of(lo)) ** 2 + (2 ** lo) ** 2
