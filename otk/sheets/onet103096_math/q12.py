"""ข้อ 12 — −5, −19/4, −18/4, −17/4, −4 rises by 1/4 each time; the others do not have equal steps.

``rows`` are the five sequences. The answer is the option number. ``check`` compares each term with its neighbours."""
from fractions import Fraction as F

ROWS = ((F(1), F(11, 10), F(111, 100), F(1111, 1000), F(11111, 10000)), (1, -1, 1, -1, 1), (-5, 7, -9, 11, -13),
        (F(-5), F(-19, 4), F(-18, 4), F(-17, 4), F(-4)), tuple(-5 + 10 ** k for k in range(1, 6)))
PARAMS = {'rows': ROWS}
ANSWER = 4
VARIANTS = [{'rows': ROWS[1:]}, {'rows': ((2, 4, 8), (1, 4, 9), (3, 3, 3))}, {'rows': ((9, 7, 5), (1, 2, 4))}]


def solve(rows=ROWS):
    option, = [i for i, r in enumerate(rows, 1) if len({b - a for a, b in zip(r, r[1:])}) == 1]
    return option


def check(rows=ROWS):
    option, = [i for i, r in enumerate(rows, 1) if all(a + c == 2 * b for a, b, c in zip(r, r[1:], r[2:]))]
    return option
