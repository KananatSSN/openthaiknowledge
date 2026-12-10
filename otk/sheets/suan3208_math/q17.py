"""ข้อ 17 — father F and son S: F − S = S − 7 and 82 − F = F − S give F = 57.

The answer is the father's age. ``check`` tries ages."""

from fractions import Fraction

PARAMS = {'young': 7, 'old': 82}
ANSWER = 57
VARIANTS = [{'young': 10}, {'old': 85}, {'young': 4, 'old': 64}]


def solve(young=7, old=82):
    # F = 2S - young and S = 2F - old
    v = Fraction(2 * old + young, 3)
    return int(v) if v.denominator == 1 else float(v)


def check(young=7, old=82):
    for F in range(1, 200):
        for S in range(0, F):
            if F - S == S - young and old - F == F - S:
                return F
    return None
