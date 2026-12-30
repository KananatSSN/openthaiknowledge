"""ข้อ 2 — The braces are −1, so □ − 2 = 2.

``check`` tries the numbers; r is the right side −12."""
from fractions import Fraction

PARAMS = {'r': -12}
ANSWER = 4
VARIANTS = [{'r': -26}]


def solve(r=-12):
    inner = Fraction(r + 5, 7)
    return (3 - inner) / 2 + 2


def check(r=-12):
    return next(b for b in range(-100, 101) if -5 + 7 * (3 - 2 * (b - 2)) == r)

