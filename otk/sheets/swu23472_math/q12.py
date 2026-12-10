"""ข้อ 12 — in a regular pentagon ∠CAD = 36° (ก true) and ∠ACB = 36° too, not 70° (ข false).

The answer is the true statements. ``n`` is the polygon's number of sides. ``check`` places the pentagon on a circle and measures."""

from fractions import Fraction

PARAMS = {'n': 5, 'x': 36, 'y': 70}
ANSWER = "ก"
VARIANTS = [{'y': 36}, {'x': 40}, {'x': 40, 'y': 36}]


def solve(n=5, x=36, y=70):
    x_true = Fraction(180, n)
    y_true = Fraction(180, n)                      # base angle of the isosceles triangle ABC
    out = ("ก" if x == x_true else "") + ("ข" if y == y_true else "")
    return out or "-" 


def check(n=5, x=36, y=70):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    P = [(math.cos(math.pi / 2 - 2 * math.pi * k / n), math.sin(math.pi / 2 - 2 * math.pi * k / n)) for k in range(n)]
    A, B, C, D = P[0], P[1], P[2], P[3]
    out = ("ก" if abs(ang(A, C, D) - x) < 1e-9 else "") + ("ข" if abs(ang(C, A, B) - y) < 1e-9 else "")
    return out or "-" 
