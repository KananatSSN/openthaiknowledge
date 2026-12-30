"""ข้อ 22 — m = 12 − 72/(n + 6), so n + 6 is a divisor of 72 above 6: 8, 9, 12, 18, 24, 36, 72, seven pairs (6, 6, 6 included).

``check`` searches the pairs exactly; f is the first term."""
from fractions import Fraction

PARAMS = {'f': 6}
ANSWER = 7
VARIANTS = [{'f': 4}]


def solve(f=6):
    # (2f − m)(n + f) = 2f²
    return sum(2 * f * f % d == 0 for d in range(f + 1, 2 * f * f + 1))


def check(f=6):
    return sum(Fraction(2, m) == Fraction(1, f) + Fraction(1, n) for m in range(1, 2 * f) for n in range(1, 2 * f * f + 1))
