"""ข้อ 9 — the opposite of ก is "first red and last white": (3/7)(4/6) = 2/7, so the probability is 5/7, not 11/42.
P(first white) = 4/7 > 3/7 = P(last red): only ข.

There are ``white`` and ``red`` balls, 6 are lined up, and ``claim`` is the 11/42. ``check`` lists all the rows."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'white': 4, 'red': 3, 'claim': Fraction(11, 42)}
ANSWER = 'ข'
VARIANTS = [{'claim': Fraction(5, 7)}, {'white': 3, 'red': 4}, {'white': 2, 'red': 5, 'claim': Fraction(16, 21)}]


def solve(white, red, claim):
    n = white + red
    value = 1 - Fraction(red * white, n * (n - 1))
    return ('ก' if value == claim else '') + ('ข' if white > red else '') or 'ไม่มี'


def check(white, red, claim):
    rows = list(permutations('w' * white + 'r' * red, 6))
    either = sum(r[0] == 'w' or r[-1] == 'r' for r in rows)
    first, last = sum(r[0] == 'w' for r in rows), sum(r[-1] == 'r' for r in rows)
    return ('ก' if Fraction(either, len(rows)) == claim else '') + ('ข' if first > last else '') or 'ไม่มี'
