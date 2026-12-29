"""ข้อ 41 — 1/f(n + 1) = 1/f(n) + 2n − 1, so 1/f(101) = 1/a + 100² and f(101) = a/(1 + 10000a).

The printed key has 1,000a. ``check`` runs the recurrence with exact fractions."""
from fractions import Fraction

PARAMS = {'n': 101}
ANSWER = 'a/(1 + 10000a)'
VARIANTS = [{'n': 11}]


def solve(n=101):
    return f'a/(1 + {(n - 1) ** 2}a)'


def check(n=101):
    found = set()
    for a in (Fraction(1, 7), Fraction(3), Fraction(5, 2)):
        f = a
        for k in range(1, n):
            f = f / (1 + (2 * k - 1) * f)
        found.add((a / f - 1) / a)
    assert len(found) == 1
    return f'a/(1 + {found.pop()}a)'
