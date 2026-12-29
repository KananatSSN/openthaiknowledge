"""ข้อ 41 — Q₃ − Q₁ = 4 and Q₃ + Q₁ = 6, so half of the data lie between 1 and 5. In 2 the least value is 0 and the greatest is positive.

``check`` searches for the quartiles and for data sets."""
from itertools import product

PARAMS = {'claim': 75}                          # per cent in statement 1
ANSWER = '(2)'
VARIANTS = [{'claim': 50}]


def solve(claim=75):
    return '(1), (2)' if claim == 50 else '(2)'


def check(claim=75):
    q = [(a / 2, b / 2) for a in range(41) for b in range(a, 41) if b - a == 8 and 3 * (b - a) == 2 * (b + a)]
    one = q == [(1, 5)] and claim == 75 - 25    # from P25 to P75
    sets = [v for v in product(range(-3, 5), repeat=3) if max(v) + min(v) != 0 and max(v) - min(v) == max(v) + min(v)]
    two = bool(sets) and all(sum(v) > 0 for v in sets)
    return ', '.join(f'({i})' for i, v in enumerate((one, two), 1) if v)
