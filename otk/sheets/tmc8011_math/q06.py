"""ข้อ 6 — x + y = 1/6 and 2x + 5y = 1 give y = 2/9 and x = −1/18: quadrant 2.

``check`` uses Cramer's rule; r is the 1 on the right side of the second line."""
from fractions import Fraction

PARAMS = {'r': 1}
ANSWER = 2
VARIANTS = [{'r': 2}]


def solve(r=1):
    y = (1 - r / 3) / 3
    x = r / 6 - y
    return 1 if x > 0 and y > 0 else 2 if y > 0 else 3 if x < 0 else 4


def check(r=1):
    det = 2 * 6 - 5 * 6
    x, y = Fraction(6 - 5 * r, det), Fraction(2 * r - 6, det)
    assert 2 * x + 5 * y == 1 and 6 * x + 6 * y == r and x * y != 0
    return {(True, True): 1, (False, True): 2, (False, False): 3, (True, False): 4}[x > 0, y > 0]
