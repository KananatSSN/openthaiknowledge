"""ข้อ 10 — 45 + 20 = 65 of the 100 shirts are M or L: 13/20.

The answer is P(one of the chosen sizes). ``check`` uses the complement."""

from fractions import Fraction

PARAMS = {'counts': (35, 45, 20), 'chosen': (1, 2)}
ANSWER = Fraction(13, 20)
VARIANTS = [{'chosen': (0,)}, {'counts': (10, 20, 30, 40), 'chosen': (0, 3)}, {'chosen': (0, 2)}]


def solve(counts=(35, 45, 20), chosen=(1, 2)):
    return Fraction(sum(counts[i] for i in chosen), sum(counts))


def check(counts=(35, 45, 20), chosen=(1, 2)):
    return 1 - Fraction(sum(c for i, c in enumerate(counts) if i not in chosen), sum(counts))
