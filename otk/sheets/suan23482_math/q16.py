"""ข้อ 16 — over arrangements of 1–4 the largest a/b + b/c + c/d is x = 3/2 + 2/4 + 4/1 = 6 and the smallest y = 1/2 + 2/3 + 3/4 = 23/12;
1/y − 1/x = 12/23 − 1/6 = 0.355…, whose second decimal digit is 5 (option 3).

The answer is that digit. ``solve`` searches with fractions; ``check`` with floats."""

from fractions import Fraction

PARAMS = {'digits': (1, 2, 3, 4)}
ANSWER = 5
VARIANTS = [{'digits': (1, 2, 3, 5)}, {'digits': (2, 3, 4, 5)}, {'digits': (1, 3, 5, 7)}]
NOTE = 'The transcript records 1; both routes give x = 6, y = 23/12 and the digit 5, which is choice 3.'


def solve(digits=(1, 2, 3, 4)):
    from itertools import permutations
    vals = [Fraction(a, b) + Fraction(b, c) + Fraction(c, d) for a, b, c, d in permutations(digits)]
    v = 1 / min(vals) - 1 / max(vals)
    return int(v * 100) % 10


def check(digits=(1, 2, 3, 4)):
    from itertools import permutations
    vals = [a / b + b / c + c / d for a, b, c, d in permutations(digits)]
    v = 1 / min(vals) - 1 / max(vals)
    return int(v * 100 + 1e-12) % 10
