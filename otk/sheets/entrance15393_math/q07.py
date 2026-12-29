"""ข้อ 7 — With a common point c < b and a < d always hold, so d < a in option 3 can never be right.

As printed option 3 also has an impossible premise (a > c > b), so strictly it is empty; the solver
lists the options that no pair of intervals satisfies. ``check`` tries small whole-number intervals."""
from itertools import combinations

PARAMS = {'meet': True}                         # intervals with a common point, or without
ANSWER = '3'
VARIANTS = [{'meet': False}]


def solve(meet=True):
    return '3' if meet else '1, 2, 3, 4'


def check(meet=True):
    P = [(a, b, c, d) for a, b in combinations(range(7), 2) for c, d in combinations(range(7), 2)
         if (max(a, c) < min(b, d)) == meet]
    opts = (lambda a, b, c, d: a < c and b < d and c < b, lambda a, b, c, d: a < c and d < b and c < b,
            lambda a, b, c, d: a > c and b < c and d < a, lambda a, b, c, d: a > c and b < d and b > c)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if not any(o(*p) for p in P))
