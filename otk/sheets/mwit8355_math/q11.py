"""ข้อ 11 — mean 22 before corrections; +2, −1 and 24 − 27.8 change the total by −4.8 (the first wrote 2 too many, the second 1 too few, the
third 27.8 for 24) and the mean becomes 21.8: 22n − 4.8 = 21.8n, n = 24.

The answer is the class size. ``check`` tries every n.
"""

from fractions import Fraction

PARAMS = {"m1": Fraction(22), "m2": Fraction(109, 5), "fixes": (Fraction(-2), Fraction(1), Fraction(24) - Fraction(139, 5))}
ANSWER = 24
VARIANTS = [{"m2": Fraction(108, 5)}, {"fixes": (Fraction(-2), Fraction(-1), Fraction(-3))}, {"m1": Fraction(30), "m2": Fraction(149, 5)}]


def solve(m1=Fraction(22), m2=Fraction(109, 5), fixes=(Fraction(-2), Fraction(1), Fraction(24) - Fraction(139, 5))):
    n = sum(fixes) / (m2 - m1)
    return int(n) if n.denominator == 1 else None


def check(m1=Fraction(22), m2=Fraction(109, 5), fixes=(Fraction(-2), Fraction(1), Fraction(24) - Fraction(139, 5))):
    hits = [n for n in range(1, 10000) if m1 * n + sum(fixes) == m2 * n]
    return hits[0] if len(hits) == 1 else None
