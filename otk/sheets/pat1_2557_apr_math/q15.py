"""ข้อ 15 — choose the 3 digits in 84 ways; 3⁵ − 3·2⁵ + 3 = 150 rows use all three: 12600/9⁵ = 1400/6561.

There are ``digits`` digits to use, n places and exactly ``kinds`` different digits. ``check`` lists every number."""
from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {'digits': 9, 'n': 5, 'kinds': 3}
ANSWER = Fraction(1400, 6561)
VARIANTS = [{'kinds': 2}, {'n': 4}, {'digits': 6, 'kinds': 4}]


def solve(digits, n, kinds):
    onto = sum((-1) ** j * comb(kinds, j) * (kinds - j) ** n for j in range(kinds))
    return Fraction(comb(digits, kinds) * onto, digits ** n)


def check(digits, n, kinds):
    return Fraction(sum(len(set(r)) == kinds for r in product(range(digits), repeat=n)), digits ** n)
