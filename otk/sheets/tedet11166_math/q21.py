"""ข้อ 21 — 25 − 14 = 11 = 01011.

``check`` tries all rows of stones; a is the first number and b the result, black as 1."""
from itertools import product
from math import prod

PARAMS = {'a': '11001', 'b': '01110'}
ANSWER = 40
VARIANTS = [{'a': '11001', 'b': '01011'}]


def solve(a='11001', b='01110'):
    x = f'{int(a, 2) - int(b, 2):05b}'
    return prod(k for k, c in enumerate(x, 1) if c == '1')


def check(a='11001', b='01110'):
    value = lambda s: sum(w * int(c) for w, c in zip((16, 8, 4, 2, 1), s))
    for row in product('01', repeat=5):
        if value(a) - value(row) == value(b):
            return prod(k for k in range(1, 6) if row[k - 1] == '1')

