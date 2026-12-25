"""ข้อ 44 — the class 50–59 has 20 − 12 = 8 people: 57 = 49.5 + 10(n/2 − 12)/8 gives n/2 = 18, n = 36.

``median``, ``below`` and ``upto`` are the 57, 12 and 20. ``check`` tries n."""
from fractions import Fraction

PARAMS = {'median': 57, 'below': 12, 'upto': 20}
ANSWER = 36
VARIANTS = [{'median': Fraction(109, 2)}, {'below': 10}, {'below': 5, 'upto': 25, 'median': 52}]


def solve(median, below, upto):
    return 2 * (below + (upto - below) * (Fraction(median) - Fraction(99, 2)) / 10)


def check(median, below, upto):
    for n in range(1, 400):
        for half in (0, Fraction(1, 2)):
            people = n + half
            place = (people / 2 - below) / Fraction(upto - below)
            if 0 <= place <= 1 and 49.5 + 10 * place == median:
                return people
    return None
