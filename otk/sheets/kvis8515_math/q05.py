"""ข้อ I.5 — rectangle ABCD (A, C opposite), P inside: PA² + PC² = PB² + PD² (British flag), so PB² − PA² = PC² − PD² = 75; with PA + PB = 10,
PB − PA = 7.5, PA = 5/4, PB = 35/4 and 48·PA·PB = 525.

The answer is m·PA·PB (m = 48). ``solve`` uses the closed form; ``check`` confirms the flag theorem on a random rectangle and finds PA
by bisection.
"""

import random

PARAMS = {"D": 75.0, "S": 10.0, "m": 48}
ANSWER = 525.0
VARIANTS = [{"D": 36.0}, {"S": 12.0, "D": 0.0}, {"m": 1}]
TOL = 1e-6


def solve(D=75.0, S=10.0, m=48):
    return m * (S * S - (D / S) ** 2) / 4


def check(D=75.0, S=10.0, m=48):
    rng = random.Random(7)
    x1, x2, y1, y2 = -rng.uniform(1, 5), rng.uniform(1, 5), -rng.uniform(1, 5), rng.uniform(1, 5)
    A, B, C, Dd = (x1, y2), (x1, y1), (x2, y1), (x2, y2)

    def d2(Q):
        return Q[0] ** 2 + Q[1] ** 2

    if abs(d2(A) + d2(C) - d2(B) - d2(Dd)) > 1e-9:
        return None
    lo, hi = 0.0, S / 2
    for _ in range(200):
        pa = (lo + hi) / 2
        lo, hi = (pa, hi) if (S - pa) ** 2 - pa ** 2 > D else (lo, pa)
    pa = (lo + hi) / 2
    return m * pa * (S - pa)
