"""ข้อ 20 — The first day is the 8th.

``check`` tries the first day; s is the sum."""
from fractions import Fraction

PARAMS = {'s': 117}
ANSWER = 81
VARIANTS = [{'s': 124}]


def solve(s=117):
    x = Fraction(s - (0 + 2 + 3 + 8 + 15 + 16 + 17), 7)
    return sum(x + k for k in (1, 7, 9, 10, 14))


def check(s=117):
    rows = ('c#cc', '#c##', '#ccc')
    for first in range(1, 15):
        days = {(r, c): first + 7 * r + c for r in range(3) for c in range(4)}
        if sum(d for (r, c), d in days.items() if rows[r][c] == 'c') == s:
            return sum(d for (r, c), d in days.items() if rows[r][c] == '#')
    return None

