"""ข้อ 14 — The solid lines x + y = 1 and x = 3 belong to the region and the dashed x − y = 1 does not: option 4.

``upper`` tells whether the upper line is solid. The answer is the option number. ``check`` tests points."""
from fractions import Fraction

PARAMS = {'upper': False, 'lower': True, 'right': True}
ANSWER = 4
VARIANTS = [{'upper': True}, {'upper': True, 'lower': False, 'right': False}]
OPTIONS = {
    1: lambda x, y: 1 <= x <= 3 and x - 1 < y < 1 - x, 2: lambda x, y: 1 <= x <= 3 and x - 1 <= y <= 1 - x,
    3: lambda x, y: 1 < x < 3 and 1 - x < y <= x - 1, 4: lambda x, y: 1 < x <= 3 and 1 - x <= y < x - 1,
    5: lambda x, y: 1 < x <= 3 and 1 - x <= y <= x - 1,
}


def solve(upper=False, lower=True, right=True):
    # (upper line, lower line, x = 3) as they belong to options 3, 4 and 5
    return {(True, False, False): 3, (False, True, True): 4, (True, True, True): 5}[upper, lower, right]


def check(upper=False, lower=True, right=True):
    half = Fraction(1, 2)
    points = {(Fraction(2), Fraction(0)): True, (Fraction(2), Fraction(1)): upper, (Fraction(2), Fraction(-1)): lower,
              (Fraction(3), half): right, (Fraction(2), Fraction(3, 2)): False, (half, Fraction(0)): False}
    option, = [k for k, f in OPTIONS.items() if all(f(*p) == t for p, t in points.items())]
    return option
