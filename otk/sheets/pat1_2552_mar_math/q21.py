"""ข้อ 21 — −(2y + 1) = 9 gives y = −5, xy − 2 = 13 gives x = −3. Down the first column: 13 + 2·9 + 2·(4 + x) = 33.

``c11`` and ``c21`` are the 13 and 9. ``check`` tries whole x and y and uses Sarrus' rule."""
from fractions import Fraction

PARAMS = {'c11': 13, 'c21': 9}
ANSWER = 33
VARIANTS = [{'c21': -3}, {'c11': 4, 'c21': -5}, {'c11': 0, 'c21': 1}]


def solve(c11, c21):
    y = Fraction(-c21 - 1, 2)
    x = (c11 + 2) / y
    return c11 + 2 * c21 + 2 * (4 + x)


def check(c11, c21):
    out = []
    for x in range(-30, 31):
        for y in range(-30, 31):
            if x * y - 2 * 1 == c11 and -(2 * y - -1 * 1) == c21:
                out.append(x * y + 2 * 2 * 2 + -1 * 2 * 1 - (-1 * x * 2) - 2 * 2 * y - 1 * 2 * 1)
    return out[0] if len(out) == 1 else None
