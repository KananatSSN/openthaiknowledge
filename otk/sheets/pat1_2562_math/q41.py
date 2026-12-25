"""ข้อ 41 — Σf = 2a² + 7a and Σfx = 5a² + 20a + 8; a mean of 2.8 gives 3a² − 2a − 40 = 0, a = 4, and 60 students.

Table, as printed: scores 0–5 with a − 2, a, a², (a + 1)², 2a, a + 1 students. ``check`` writes out the list of scores
for each a."""
from fractions import Fraction
from math import isqrt

PARAMS = {'mean': Fraction(14, 5)}
ANSWER = 60
VARIANTS = [{'mean': Fraction(113, 39)}, {'mean': Fraction(233, 85)}, {'mean': Fraction(154, 57)}]


def solve(mean):
    n, d = mean.numerator, mean.denominator
    A, B, C = 2 * n - 5 * d, 7 * n - 20 * d, -8 * d      # (2m − 5)a² + (7m − 20)a − 8 = 0
    root = isqrt(B * B - 4 * A * C)
    a = Fraction(-B + root, 2 * A)
    return 2 * a * a + 7 * a if a.denominator == 1 and a > 0 else None


def check(mean):
    for a in range(2, 40):
        scores = [x for x, f in enumerate((a - 2, a, a * a, (a + 1) ** 2, 2 * a, a + 1)) for _ in range(f)]
        if Fraction(sum(scores), len(scores)) == mean:
            return len(scores)
    return None
