"""ข้อ 9 — P(X = k) = 2ᵏ⁻¹/1023, and (32 − 1)/1023 = 1/33.

``n`` and ``i`` are the 10 and 6. ``check`` builds the table of chances."""
from fractions import Fraction

PARAMS = {'n': 10, 'i': 6}
ANSWER = 33
VARIANTS = [{'i': 3}, {'n': 4, 'i': 2}, {'n': 12, 'i': 7}]


def solve(n, i):
    return Fraction(2 ** n - 1, 2 ** (i - 1) - 1)


def check(n, i):
    row = [Fraction(1)]
    while len(row) < n:
        row.append(2 * row[-1])
    row = [v / sum(row) for v in row]
    return 1 / (row[i - 1] - row[0])
