"""ข้อ 15 — 2·8! seatings have the two together, and 2·2·7! of them the third next to them: (2·8! − 4·7!)/9! = 1/6.

``n`` is the 10. ``check`` lists the seats of the three."""
from fractions import Fraction
from itertools import permutations
from math import factorial

PARAMS = {'n': 10}
ANSWER = Fraction(1, 6)
VARIANTS = [{'n': 4}, {'n': 6}, {'n': 12}]


def solve(n):
    return Fraction(2 * factorial(n - 2) - 4 * factorial(n - 3), factorial(n - 1))


def check(n):
    near = lambda a, b: (a - b) % n in (1, n - 1)
    seats = list(permutations(range(n), 3))
    return Fraction(sum(near(a, b) and not near(a, c) and not near(b, c) for a, b, c in seats), len(seats))
