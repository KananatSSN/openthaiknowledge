"""ข้อ 2 — a = −1, x = 0, b = 1 refutes 1 and 2, and a = 1, x = 2, b = 3 refutes 3: all three are wrong.

The answer is the option letter; ``check`` tries a grid of fractions; unit says that a and b are fixed as 0 and 1."""
from fractions import Fraction

PARAMS = {'unit': False}
ANSWER = 'E'
VARIANTS = [{'unit': True}]


def solve(unit=False):
    # between 0 and 1 the square stays between 0 and 1
    return 'C' if unit else 'E'


def check(unit=False):
    grid = [Fraction(k, 6) for k in range(-18, 19)]
    good = [True] * 3
    for a in grid:
        for b in grid:
            if a < b and (not unit or (a, b) == (0, 1)):
                for x in grid:
                    if a < x < b:
                        s = x * x
                        for i, ok in enumerate((s < a, s > b, a < s < b)):
                            good[i] &= ok
    return 'D' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'E'

