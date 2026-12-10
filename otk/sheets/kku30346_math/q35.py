"""ข้อ 35 — L₁: y = 3x − 1 through (1, 2); L₂: y = −x/3 + 7/3. L₁ is not y = 3x + 1, L₁ does pass through quadrant III, (0, 3) is
not on L₂, and L₂ (falling, intercept 7/3) misses quadrant III: option 4.

The answer is the true option. ``solve`` uses slope-intercept rules; ``check`` samples points.
"""

from fractions import Fraction

PARAMS = {"P": (1, 2), "m": 3}
ANSWER = 4
VARIANTS = [{"m": 2}, {"P": (3, 1)}, {"m": -3}]


def _pick(c):
    hits = [k for k, v in c.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(P=(1, 2), m=3):
    b1 = P[1] - m * Fraction(P[0])
    m2 = Fraction(-1, m)
    b2 = P[1] - m2 * P[0]
    q3 = lambda mm, bb: mm > 0 or bb < 0
    return _pick({1: (m, b1) == (3, 1), 2: not q3(m, b1), 3: b2 == 3, 4: not q3(m2, b2)})


def check(P=(1, 2), m=3):
    L1 = lambda x: P[1] + m * (x - P[0])
    L2 = lambda x: P[1] - Fraction(1, m) * (x - P[0])
    xs = [Fraction(-k, 4) for k in range(1, 4001)]
    return _pick({1: all(L1(x) == 3 * x + 1 for x in (0, 1)), 2: not any(L1(x) < 0 for x in xs), 3: L2(0) == 3,
                  4: not any(L2(x) < 0 for x in xs)})
