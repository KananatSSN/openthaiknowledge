"""ข้อ 34 — the pairs of terms are 20, 45 = 20r², so r² = 9/4 and the next pair is 45·9/4 = 101.25: 166.25.

``two`` and ``four`` are the 20 and 65. ``check`` finds r by bisection and adds six terms."""
from fractions import Fraction

PARAMS = {'two': 20, 'four': 65}
ANSWER = Fraction(665, 4)
TOL = 1e-7
VARIANTS = [{'four': 100}, {'two': 3, 'four': 15}, {'two': 12, 'four': 15}]


def solve(two, four):
    pair = four - two
    return four + Fraction(pair * pair, two)


def check(two, four):
    terms = lambda r, n: [two / (1 + r) * r ** k for k in range(n)]
    lo, hi = 0.0, 100.0
    for _ in range(100):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if sum(terms(r, 4)) < four else (lo, r)
    return sum(terms(lo, 6))
