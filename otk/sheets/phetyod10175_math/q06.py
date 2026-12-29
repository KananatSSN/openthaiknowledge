"""ข้อ 6 — (x − 3)(x + 2)/(x + 2) = 10^(x − 4), so x − 3 = 10^(x − 4) and x = 4.

``check`` tests the integers above 3."""
from math import log10

PARAMS = {'c': 4}
ANSWER = '{4}'
VARIANTS = [{'c': 12}]


def solve(c=4):
    hits = [10 ** k + 3 for k in range(6) if 10 ** k + 3 - c == k]
    return '{' + ', '.join(map(str, hits)) + '}'


def check(c=4):
    hits = [x for x in range(4, 3000) if abs(log10(x * x - x - 6) - x - log10(x + 2) + c) < 1e-9]
    return '{' + ', '.join(map(str, hits)) + '}'
