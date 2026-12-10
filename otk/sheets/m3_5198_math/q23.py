"""ข้อ 23 — ∠BOD = 36° leaves ∠AOD = 144° on the diameter AB, and the inscribed x = ∠ACD = 144°/2 = 72° (option 4).

The answer is x for ∠BOD. ``check`` places A at the top, B at the bottom, D on the lower right and C on the lower left."""

from fractions import Fraction

PARAMS = {'bod': 36}
ANSWER = 72
VARIANTS = [{'bod': 50}, {'bod': 20}, {'bod': 70}]
TOL = 1e-9


def solve(bod=36):
    return Fraction(180 - bod, 2) if (180 - bod) % 2 else (180 - bod) // 2


def check(bod=36):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A = P(90)
    D = P(270 + bod)
    C = P(220)
    v = ang(C, A, D)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
