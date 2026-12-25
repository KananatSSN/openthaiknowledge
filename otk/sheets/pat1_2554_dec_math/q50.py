"""ข้อ 50 — stepping back three times, a(4, 4) = a(4, 1) + 3a(3, 1) + 3a(2, 1) + a(1, 1) = 4 + 3a(3, 1) + 15 + 10 = 50: 7.

``first`` are a(1, 1), a(2, 1), a(4, 1) and ``last`` the 50. ``check`` runs the rule with trial values."""
from fractions import Fraction

PARAMS = {'first': (10, 5, 4), 'last': 50}
ANSWER = 7
VARIANTS = [{'last': 41}, {'first': (1, 2, 3)}, {'first': (0, 5, -1), 'last': 20}]


def solve(first, last):
    return Fraction(last - first[2] - 3 * first[1] - first[0], 3)


def check(first, last):
    def corner(x):
        start = {1: first[0], 2: first[1], 3: x, 4: first[2]}

        def a(n, m):
            return start[n] if m == 1 else a(n, m - 1) + a(n - 1, m - 1)
        return a(4, 4)
    zero = corner(0)
    return Fraction(last - zero, corner(1) - zero)
