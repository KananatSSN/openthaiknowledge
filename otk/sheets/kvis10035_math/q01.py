"""ข้อ 1 — a goose day halves the fish, a no-goose day multiplies them by 3/2: S·(3/2)ᵃ(1/2)ᵇ = E with (S, E) = (256, 18) means
3ᵃ/2^(a+b) = 18/256 = 3²/2⁷, so a = 2 and the goose days b = 5.

The answer is b. ``solve`` reads the powers of 3 and 2 off E/S; ``check`` tries every a, b ≤ 30.
"""

from fractions import Fraction

PARAMS = {"S": 256, "E": 18}
ANSWER = 5
VARIANTS = [{"S": 64, "E": 27}, {"S": 512, "E": 81}, {"S": 128, "E": 1}]


def solve(S=256, E=18):
    r = Fraction(E, S)
    a, num = 0, r.numerator
    while num % 3 == 0:
        num, a = num // 3, a + 1
    return r.denominator.bit_length() - 1 - a


def check(S=256, E=18):
    hits = [b for a in range(31) for b in range(31) if Fraction(S) * Fraction(3, 2) ** a * Fraction(1, 2) ** b == E]
    return hits[0] if len(hits) == 1 else None
