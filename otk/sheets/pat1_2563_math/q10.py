"""ข้อ 10 — 4x + y = (3x + y) + x ≤ 9 + 3, and (3, 0) reaches 12 whatever a > 0 is.

P = px + y with p ≥ 3 and the first constraint is x + ay ≤ 3. ``check`` walks along x and takes the highest y allowed."""
from fractions import Fraction

PARAMS = {'p': 4, 'a': 1}
ANSWER = 12
VARIANTS = [{'a': Fraction(1, 5)}, {'a': 6}, {'p': 7, 'a': Fraction(1, 3)}]


def solve(p, a):
    return 9 + 3 * (p - 3)


def check(p, a):
    best = None
    for i in range(0, 1001):
        x = Fraction(i, 250)
        y = min((3 - x) / a, 9 - 3 * x)
        if y >= 0:
            best = max(best or 0, p * x + y)
    return best
