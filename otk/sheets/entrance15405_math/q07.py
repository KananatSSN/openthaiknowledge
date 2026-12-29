"""ข้อ 7 — The sum is 4 and the product 1.

``check`` puts the numbers into the options."""
from math import sqrt

PARAMS = {'pair': (2 - sqrt(3), 2 + sqrt(3))}
ANSWER = '5'
VARIANTS = [{'pair': (2, -1)}]
_O = ((1, 1, -2), (1, 2, -3), (1, -1, -2), (2, 3, 1), (1, -4, 1))


def solve(pair=(2 - sqrt(3), 2 + sqrt(3))):
    s, p = sum(pair), pair[0] * pair[1]
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if abs(b / a + s) + abs(c / a - p) < 1e-9)


def check(pair=(2 - sqrt(3), 2 + sqrt(3))):
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if all(abs(a * x * x + b * x + c) < 1e-9 for x in pair))
