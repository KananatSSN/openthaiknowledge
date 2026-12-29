"""ข้อ 36 — 3·4·5/C(12, 3) = 60/220.

``check`` lists the choices of three."""
from itertools import combinations

PARAMS = {'n': 12}
ANSWER = 3 / 11
VARIANTS = [{'n': 13}]


def solve(n=12):
    return 3 * 4 * (n - 7) / (n * (n - 1) * (n - 2) / 6)


def check(n=12):
    c = list(combinations('r' * 3 + 'g' * 4 + 'b' * (n - 7), 3))
    return sum(len(set(x)) == 3 for x in c) / len(c)
