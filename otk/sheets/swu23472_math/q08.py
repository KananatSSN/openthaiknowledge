"""ข้อ 8 — with N staff the totals rise from 75N by 6 + 5 + 4 + 3(N − 3) = 3N + 6 to 78.3N: 0.3N = 6, N = 20.

The answer is the number of staff. Averages are in tenths. ``check`` tries N."""

from fractions import Fraction

PARAMS = {'old': 750, 'new': 783, 'top': (6, 5, 4), 'rest': 3}
ANSWER = 20
VARIANTS = [{'new': 785}, {'rest': 2, 'new': 773}, {'top': (8, 6, 4)}]


def solve(old=750, new=783, top=(6, 5, 4), rest=3):
    k = len(top)
    N = Fraction(10 * (sum(top) - rest * k), (new - old) - 10 * rest)
    return int(N) if N.denominator == 1 else None


def check(old=750, new=783, top=(6, 5, 4), rest=3):
    for N in range(len(top) + 1, 10 ** 4):
        if 10 * (sum(top) + rest * (N - len(top))) + old * N == new * N:
            return N
    return None
