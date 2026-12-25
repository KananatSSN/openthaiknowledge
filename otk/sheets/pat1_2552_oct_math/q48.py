"""ข้อ 48 — Q₁ is at place 1.5 and Q₃ at 4.5, so the outer pairs add to 10 and 40. The middle number is 60 − 50 = 10.

``mean``, ``q1`` and ``q3`` are the 12, 5 and 20. ``check`` builds such data and tries the middle number."""
from fractions import Fraction

PARAMS = {'mean': 12, 'q1': 5, 'q3': 20}
ANSWER = 10
VARIANTS = [{'mean': 11, 'q3': 17}, {'mean': 8, 'q1': 3, 'q3': 14}, {'mean': 10, 'q1': 4, 'q3': 15}]


def solve(mean, q1, q3):
    return 5 * mean - 2 * q1 - 2 * q3


def check(mean, q1, q3):
    def at(data, part):
        place = part * (len(data) + 1)
        k = int(place)
        return data[k - 1] + (place - k) * (data[k] - data[k - 1])
    for n in range(2 * q1 + 2, 2 * q3 - 1):
        data = [q1 - 1, q1 + 1, Fraction(n, 2), q3 - 1, q3 + 1]
        if sum(data) == 5 * mean and at(data, Fraction(1, 4)) == q1 and at(data, Fraction(3, 4)) == q3:
            return at(data, Fraction(1, 2))
    return None
