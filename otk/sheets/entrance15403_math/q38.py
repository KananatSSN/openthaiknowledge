"""ข้อ 38 — The multiples of 3 up to 30 and the roots 1, 3, 6 make 11 dates, one of them the birthday: 1/11, which is not listed.

``check`` lists the days of September."""
from fractions import Fraction as F

PARAMS = {'told': True}                         # the friend knows the hint
ANSWER = '5'
VARIANTS = [{'told': False}]                    # then: the chance that a day of the month fits the hint
_O = (F(1, 3), F(2, 3), F(11, 15), F(11, 30))


def solve(told=True):
    p = F(1, 11) if told else F(30 // 3 + 1, 30)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == p) or '5'


def check(told=True):
    D = [d for d in range(1, 31) if d % 3 == 0 or d ** 3 - 10 * d * d + 27 * d - 18 == 0]
    p = F(1, len(D)) if told else F(len(D), 30)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == p) or '5'
