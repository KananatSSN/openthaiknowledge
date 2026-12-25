"""ข้อ 48 — the graphs meet at (2, 5) and (8, 3), opposite corners of a rectangle with sides of slope ±1. The vertex of ∧ is
(4, 7) = (a + 1, b), so a = 3, b = 7; the vertex of ∨ is (6, 1) = (c, −d), so c = 6, d = −1. The sum is 15.

``P`` and ``Q`` are the meeting points. ``check`` tries quarter steps for the two vertices."""
from fractions import Fraction

PARAMS = {'P': (2, 5), 'Q': (8, 3)}
ANSWER = 15
VARIANTS = [{'Q': (6, 5)}, {'P': (0, 0), 'Q': (4, 2)}, {'P': (-3, 1), 'Q': (5, -1)}]


def solve(P, Q):
    # ∧: up from P with slope 1, down to Q with slope −1; ∨ the other way round
    top_x = Fraction(Q[1] - P[1] + P[0] + Q[0], 2)
    low_x = Fraction(P[1] - Q[1] + P[0] + Q[0], 2)
    a, b = top_x - 1, P[1] + top_x - P[0]
    c, d = low_x, -(P[1] - (low_x - P[0]))
    return a + b + c + d


def check(P, Q):
    out = set()
    steps = [Fraction(k, 2) for k in range(-40, 41)]
    tops = [(a, P[1] + abs(P[0] - 1 - a)) for a in steps if P[1] + abs(P[0] - 1 - a) == Q[1] + abs(Q[0] - 1 - a)]
    lows = [(c, abs(P[0] - c) - P[1]) for c in steps if abs(P[0] - c) - P[1] == abs(Q[0] - c) - Q[1]]
    for a, b in tops:
        for c, d in lows:
            out.add(a + b + c + d)
    return out.pop() if len(out) == 1 else None
