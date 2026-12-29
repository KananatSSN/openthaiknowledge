"""ข้อ 11 — The tree grows 7.5/5 = 1.5 m a year, so 4.5 m in 3 years.

``check`` uses a line through two heights."""
from fractions import Fraction

PARAMS = {'gain': (15, 2), 'ages': (6, 9)}
ANSWER = 4.5
VARIANTS = [{'gain': (6, 1)}, {'ages': (6, 10)}, {'gain': (5, 1), 'ages': (5, 7)}]


def solve(gain=(15, 2), ages=(6, 9)):
    return Fraction(*gain) / 5 * (ages[1] - ages[0])


def check(gain=(15, 2), ages=(6, 9)):
    h5, h10 = Fraction(4), 4 + Fraction(*gain)

    def height(age):
        return (h5 * (10 - age) + h10 * (age - 5)) / 5
    return height(ages[1]) - height(ages[0])
