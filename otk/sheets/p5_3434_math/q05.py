"""ข้อ 5 — with 3 eggs, buying x and using 1/9 + 2/3 = 7/9 of x leaves 3 + 2x/9 = 7, so x = 18 (option 4).

The answer is the number bought. ``check`` tries numbers of eggs."""

from fractions import Fraction

PARAMS = {'had': 3, 'a': (1, 9), 'b': (2, 3), 'left': 7}
ANSWER = 18
VARIANTS = [{'left': 9}, {'had': 5, 'left': 9}, {'a': (1, 4), 'b': (1, 2), 'left': 6}]


def solve(had=3, a=(1, 9), b=(2, 3), left=7):
    used = Fraction(*a) + Fraction(*b)
    v = (left - had) / (1 - used)
    return int(v) if v.denominator == 1 else float(v)


def check(had=3, a=(1, 9), b=(2, 3), left=7):
    for x in range(1, 100000):
        if had + x - x * Fraction(*a) - x * Fraction(*b) == left:
            return x
    return None
