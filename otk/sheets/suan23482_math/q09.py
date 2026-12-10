"""ข้อ 9 — A = 168/126 = 4/3, B = 2(1 − 1/7) = 12/7 and C = 121/110 = 1.1, so B > A > C (option 2).

The answer is the option. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'k': 6, 'odd': 21}
ANSWER = 2
VARIANTS = [{'k': 3}, {'odd': 11}, {'k': 9, 'odd': 31}]
NOTE = 'B is 1 + 1/3 + … + 1/21, the reciprocals of the first k triangular numbers.'


def solve(k=6, odd=21):
    A = Fraction(3 * 4 + 6 * 8 + 9 * 12, 12 * 8 + 6 * 4 + 3 * 2)
    B = 2 * (1 - Fraction(1, k + 1))
    C = Fraction(sum(range(1, odd + 1, 2)), sum(range(2, odd, 2)))
    order = sorted(("A", "B", "C"), key=lambda n: -{"A": A, "B": B, "C": C}[n])
    opts = [("A", "B", "C"), ("B", "A", "C"), ("C", "B", "A"), ("A", "C", "B")]
    return opts.index(tuple(order)) + 1 if tuple(order) in opts else 0


def check(k=6, odd=21):
    A = (12 + 48 + 108) / (96 + 24 + 6)
    B = sum(2 / (j * (j + 1)) for j in range(1, k + 1))
    C = sum(range(1, odd + 1, 2)) / sum(range(2, odd, 2))
    vals = {"A": A, "B": B, "C": C}
    order = tuple(sorted(vals, key=lambda n: -vals[n]))
    opts = [("A", "B", "C"), ("B", "A", "C"), ("C", "B", "A"), ("A", "C", "B")]
    return opts.index(order) + 1 if order in opts else 0
