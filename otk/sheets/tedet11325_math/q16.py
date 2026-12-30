"""ข้อ 16 — 400,000 · 1.04³ = 449,945.6. The answer is the option number.

``check`` adds the interest year by year; o lists the options."""
from fractions import Fraction

PARAMS = {'o': (432640, 438746, 442945, 449545, 449946)}
ANSWER = 5
VARIANTS = [{'o': (432640, 449946, 442945, 449545, 438746)}]


def solve(o=(432640, 438746, 442945, 449545, 449946)):
    return o.index(round(400000 * Fraction(104, 100) ** 3)) + 1


def check(o=(432640, 438746, 442945, 449545, 449946)):
    satang = 40000000
    for _ in range(3):
        satang += satang * 2400 // 60000
    return min(range(5), key=lambda k: abs(100 * o[k] - satang)) + 1

