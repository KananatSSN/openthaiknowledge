"""ข้อ 16 — P/2 + 300 = 3P/4 gives P = 1200; A then has 900 and needs 300 more.

The answer is the father's money. ``check`` tries prices."""

from fractions import Fraction

PARAMS = {'have': (1, 2), 'mom': 300, 'after': (3, 4)}
ANSWER = 300
VARIANTS = [{'mom': 400}, {'after': (2, 3)}, {'have': (1, 3), 'after': (2, 3)}]


def solve(have=(1, 2), mom=300, after=(3, 4)):
    P = mom / (Fraction(*after) - Fraction(*have))
    v = P - (P * Fraction(*have) + mom)
    return int(v) if v.denominator == 1 else float(v)


def check(have=(1, 2), mom=300, after=(3, 4)):
    for P in range(1, 10 ** 5):
        if Fraction(P * have[0], have[1]) + mom == Fraction(P * after[0], after[1]):
            return P - P * have[0] // have[1] - mom
    return None
