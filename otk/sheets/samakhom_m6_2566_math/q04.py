"""ข้อ 4 — (x − 3)²/4 − (y − 4)²/9 = 1 has the vertices (1, 4) and (5, 4): cos² = 21²/(17·41), and 697 cos² = 441.

``c`` is the 19. The factor is |OP|²·|OQ|², 697 here, so the answer is (OP·OQ)². ``check`` finds the vertices as the nearest points of the
two branches to the centre."""
import math
from fractions import Fraction

PARAMS = {'c': 19}
ANSWER = 441
TOL = 1e-6
VARIANTS = [{'c': 64}, {'c': -8}, {'c': -33}]


def solve(c):
    v = c + 17                                            # 9(x − 3)² − 4(y − 4)² = c + 17
    if v > 0:
        return (9 - Fraction(v, 9) + 16) ** 2
    return (9 + 16 - Fraction(-v, 4)) ** 2


def check(c):
    inside = lambda x, y: 4 * y * y - 9 * x * x + 54 * x - 32 * y + c
    best = None
    for k in range(3600):                                 # rays from the centre, half of them
        t = math.pi * k / 3600
        d = 4 * math.sin(t) ** 2 - 9 * math.cos(t) ** 2
        r2 = -inside(3, 4) / d if d else -1               # along a ray the left side is its value at the centre + d·r²
        if r2 > 0 and (best is None or r2 < best[0]):
            best = r2, t
    r, t = math.sqrt(best[0]), best[1]
    P, Q = (3 + r * math.cos(t), 4 + r * math.sin(t)), (3 - r * math.cos(t), 4 - r * math.sin(t))
    cos = (P[0] * Q[0] + P[1] * Q[1]) / (math.hypot(*P) * math.hypot(*Q))
    return (math.hypot(*P) * math.hypot(*Q) * cos) ** 2
