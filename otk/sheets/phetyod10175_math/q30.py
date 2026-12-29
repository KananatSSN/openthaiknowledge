"""ข้อ 30 — The sides are in the ratio 3 : 4 : 5 either way: d = 5 (15, 20, 25) or d = −5/3 (25/3, 20/3, 5): sums 450 and 10.

``check`` tries every difference that is a multiple of 1/6."""
from fractions import Fraction

PARAMS = {'a': 10}
ANSWER = '10 และ 450'
VARIANTS = [{'a': 20}]


def solve(a=10):
    return ' และ '.join(str(12 * a + 66 * d) for d in (Fraction(-a, 6), Fraction(a, 2)))


def check(a=10):
    sums = []
    for k in range(-300, 301):
        d = Fraction(k, 6)
        sides = sorted(a + i * d for i in (1, 2, 3))
        if sides[0] > 0 and sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2:
            sums.append(sum(a + i * d for i in range(12)))
    return ' และ '.join(map(str, sorted(sums)))
