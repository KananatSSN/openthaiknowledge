"""ข้อ 12.2 — a ⊕ b = a + sb + t, a ⊙ b = mab ((s, t, m) = (2, 0, 2), as printed): a ⊙ (b ⊕ c) = ma(b + sc + t) and (a ⊙ b) ⊕ (a ⊙ c) =
mab + smac + t agree for all a iff t = 0 (likewise on the right): distributive.

The answer is the verdict. ``check`` compares both sides on both sides at random points.
"""

import random

PARAMS = {"s": 2.0, "t": 0.0, "m": 2.0}
ANSWER = "distributive"
VARIANTS = [{"t": 1.0}, {"s": 3.0}, {"m": 5.0}]


def solve(s=2.0, t=0.0, m=2.0):
    return "distributive" if t == 0 or m == 0 and t == 0 else "not distributive"


def check(s=2.0, t=0.0, m=2.0):
    def plus(a, b):
        return a + s * b + t

    def times(a, b):
        return m * a * b

    rng = random.Random(9)
    for _ in range(100):
        a, b, c = (rng.uniform(-3, 3) for _ in range(3))
        if abs(times(a, plus(b, c)) - plus(times(a, b), times(a, c))) > 1e-9 or \
                abs(times(plus(b, c), a) - plus(times(b, a), times(c, a))) > 1e-9:
            return "not distributive"
    return "distributive"
