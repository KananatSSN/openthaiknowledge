"""ข้อ 16 — (2m − 109)(2n − 109) = 109² with m ≠ n gives 1·109²: m = 55, n = 5995.

The pair the other way round fits too; the smaller number is put first. ``p`` is the prime 109. ``check`` tries every m."""
from fractions import Fraction

PARAMS = {'p': 109}
ANSWER = (55, 5995)
VARIANTS = [{'p': 3}, {'p': 7}, {'p': 13}]


def solve(p):
    return (p + 1) // 2, p * (p + 1) // 2


def check(p):
    out = []
    for m in range(1, 2 * p):
        rest = Fraction(2, p) - Fraction(1, m)
        if rest > 0 and rest.numerator == 1 and rest.denominator > m:
            out.append((m, rest.denominator))
    return out[0] if len(out) == 1 else None
