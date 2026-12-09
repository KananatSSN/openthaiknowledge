"""ข้อ 8 — 2(x − 1) = 5x − 8 gives x = 2, so x + 2 = 4 (option 3).

The answer is x + 2. ``check`` tries x in −100…100.
"""

from fractions import Fraction

PARAMS = {"rhs": (5, -8)}
ANSWER = 4
VARIANTS = [{"rhs": (3, -10)}, {"rhs": (4, -14)}, {"rhs": (1, -5)}]


def solve(rhs=(5, -8)):
    x = Fraction(-2 - rhs[1], rhs[0] - 2)
    return int(x + 2) if x.denominator == 1 else float(x + 2)


def check(rhs=(5, -8)):
    hits = [x + 2 for x in range(-100, 101) if 2 * (x - 1) == rhs[0] * x + rhs[1]]
    return hits[0] if hits else None
