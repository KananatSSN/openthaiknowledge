"""ข้อ 10 — papaya : coconut = 5 : 2 with 210 papayas gives 84 coconut palms (option 3).

The answer is the coconut count. ``check`` tries counts."""

from fractions import Fraction

PARAMS = {'p': 5, 'q': 2, 'P': 210}
ANSWER = 84
VARIANTS = [{'P': 150}, {'q': 3}, {'p': 7, 'q': 4, 'P': 280}]


def solve(p=5, q=2, P=210):
    v = Fraction(q * P, p)
    return int(v) if v.denominator == 1 else float(v)


def check(p=5, q=2, P=210):
    for c in range(0, 100000):
        if c * p == P * q:
            return c
    return None
