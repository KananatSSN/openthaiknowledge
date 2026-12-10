"""ข้อ 21 — (7·5 + 5b)/(12(5 + b)) = 4/9 gives 315 + 45b = 240 + 48b, so b = 25 blue balls.

The answer is b for P(same) = p. ``check`` tries b."""

from fractions import Fraction

PARAMS = {'p': (4, 9)}
ANSWER = 25
VARIANTS = [{'p': (5, 9)}, {'p': (1, 2)}, {'p': (17, 36)}]


def solve(p=(4, 9)):
    P = Fraction(*p)
    # (35 + 5b) = 12P(5 + b)
    v = (35 - 60 * P) / (12 * P - 5)
    return int(v) if v.denominator == 1 else float(v)


def check(p=(4, 9)):
    for b in range(1, 10000):
        if Fraction(7 * 5 + 5 * b, 12 * (5 + b)) == Fraction(*p):
            return b
    return None
