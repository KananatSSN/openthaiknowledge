"""ข้อ 27 — The number is under 60 when the first ticket is 1, 3 or 5: 3/5.

``check`` lists the 20 numbers."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'tickets': (1, 3, 5, 7, 9), 'under': 60}
ANSWER = Fraction(3, 5)
VARIANTS = [{'under': 40}, {'under': 80}, {'tickets': (2, 4, 6, 8), 'under': 50}]


def solve(tickets=(1, 3, 5, 7, 9), under=60):
    return Fraction(sum(10 * t < under for t in tickets), len(tickets))


def check(tickets=(1, 3, 5, 7, 9), under=60):
    numbers = [10 * a + b for a, b in permutations(tickets, 2)]
    return Fraction(sum(n < under for n in numbers), len(numbers))
