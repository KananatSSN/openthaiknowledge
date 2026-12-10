"""ข้อ 5 — after every odd step the cup holds ½ (pouring 1/(2k) of it leaves the split even again): after step 9, ½.

The answer is the cup's fraction. ``check`` pours step by step."""

from fractions import Fraction

PARAMS = {'steps': 9}
ANSWER = 0.5
VARIANTS = [{'steps': 2}, {'steps': 4}, {'steps': 11}]
TOL = 1e-12


def solve(steps=9):
    if steps % 2:
        return 0.5
    # after an even step 2m: the glass gave 1/(2m+1) of its 1/2 back
    m = steps // 2
    return float(Fraction(1, 2) + Fraction(1, 2) / (2 * m + 1))


def check(steps=9):
    cup, glass = Fraction(1), Fraction(0)
    for k in range(1, steps + 1):
        if k % 2:
            x = cup / (k + 1)
            cup, glass = cup - x, glass + x
        else:
            x = glass / (k + 1)
            cup, glass = cup + x, glass - x
    return float(cup)
