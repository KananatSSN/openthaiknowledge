"""ข้อ 22 — the inscribed x = ∠ABC subtends the same arc as the central ∠AOC = 42°, so x = 21° (option 1).

The answer is x for ∠AOC. ``check`` places the points on the unit circle."""

from fractions import Fraction

PARAMS = {'aoc': 42}
ANSWER = 21
VARIANTS = [{'aoc': 60}, {'aoc': 100}, {'aoc': 150}]
TOL = 1e-9


def solve(aoc=42):
    return Fraction(aoc, 2) if aoc % 2 else aoc // 2


def check(aoc=42):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A, C, B = P(270 - aoc / 2), P(270 + aoc / 2), P(90)
    v = ang(B, A, C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
