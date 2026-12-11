"""ข้อ 30 — the product is odd only when all three digits are odd: 5³ = 125 of the 900 labels, so P(even) = 775/900 = 31/36.

The answer is P(product of digits even) for the labels lo … hi. ``check`` lists every label."""

from fractions import Fraction

PARAMS = {'lo': 100, 'hi': 999}
ANSWER = Fraction(31, 36)
VARIANTS = [{'lo': 10, 'hi': 99}, {'lo': 1000, 'hi': 9999}, {'lo': 1, 'hi': 9}]


def solve(lo=100, hi=999):
    L = len(str(lo))
    assert lo == 10 ** (L - 1) and hi == 10 ** L - 1
    return 1 - Fraction(5 ** L, hi - lo + 1)


def check(lo=100, hi=999):
    def prod(n):
        p = 1
        for ch in str(n):
            p *= int(ch)
        return p
    return Fraction(sum(1 for n in range(lo, hi + 1) if prod(n) % 2 == 0), hi - lo + 1)
