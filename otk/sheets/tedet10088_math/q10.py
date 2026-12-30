"""ข้อ 10 — With a = 6 and b = 6 there are solutions, so the fourth statement fails. The answer is the option number.

``check`` tests the statements with many numbers; m is the 6 of the last three statements."""
from fractions import Fraction

PARAMS = {'m': 6}
ANSWER = 4
VARIANTS = [{'m': 5}]


def solve(m=6):
    return 4 if m == 6 else None


def check(m=6):
    def count(a, b):                         # number of solutions: 0, 1 or 2 for endless
        return 1 if a != 6 else 2 if b == 6 else 0
    rng = range(-9, 10)
    true = [3 * 2 + 0 == 6, 1 + 2 * Fraction(1, 2) == 2 and 3 - 2 * Fraction(1, 2) == 2,
            all(count(a, b) == 1 for a in rng for b in rng if a != m), all(count(m, b) == 0 for b in rng), count(m, 6) == 2]
    return true.index(False) + 1 if true.count(False) == 1 else None

