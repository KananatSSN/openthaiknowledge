"""ข้อ 5 — a has the wrong sign; b and c hold. The answer is the option number.

``check`` puts numbers in both sides; w is the sign of the last term of statement a."""
from fractions import Fraction

PARAMS = {'w': 1}
ANSWER = 3
VARIANTS = [{'w': -1}]


def solve(w=1):
    return {(False, True, True): 3, (True, True, True): 5}[w == -1, True, True]


def check(w=1):
    r = range(1, 6)
    a = all(4 * x * (2 * y - 1) == 8 * x * y + w * 4 * x for x in r for y in r)
    b = all(Fraction(-5 * x * x * y + 10 * x * y * y, 5 * x * y) == -x + 2 * y for x in r for y in r)
    c = all(2 * (x - y) - 5 * x * (x - 1) == -5 * x * x + 7 * x - 2 * y for x in r for y in r)
    return {(False, False, True): 1, (True, True, False): 2, (False, True, True): 3, (True, False, True): 4, (True, True, True): 5}[a, b, c]

