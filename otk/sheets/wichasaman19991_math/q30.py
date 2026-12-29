"""ข้อ 30 — Window seats A1–A5 and D1–D4 are 9 of the 20 seats, so the probability is 0.45.

From the plan, rows 1–``full`` have A–D and the later rows only A and B. ``check`` lists the seats."""
from fractions import Fraction

PARAMS = {'rows': 6, 'full': 4, 'barred': 6}
ANSWER = Fraction(45, 100)
VARIANTS = [{'barred': 2}, {'full': 5}, {'rows': 8, 'full': 6, 'barred': 8}]


def solve(rows=6, full=4, barred=6):
    windows = rows + full - (2 if barred <= full else 1)
    return Fraction(windows, 4 * full + 2 * (rows - full))


def check(rows=6, full=4, barred=6):
    seats = [(r, s) for r in range(1, rows + 1) for s in ('ABCD' if r <= full else 'AB')]
    good = [seat for seat in seats if seat[1] in 'AD' and seat[0] != barred]
    return Fraction(len(good), len(seats))
