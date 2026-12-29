"""ข้อ 22 — x² − 4x − 4 = −x has the roots 4 and −1, so 1 is false. 7 = 1 · 7 serves for 4.

``check`` tests numbers and small sets."""
from itertools import product

PARAMS = {'c': -4}                              # x² − 4x + c
ANSWER = '1'
VARIANTS = [{'c': 5}]


def solve(c=-4):
    return '1' if 9 - 4 * c >= 0 else 'ไม่มี'


def check(c=-4):
    X = [k / 64 for k in range(-1280, 1281)]
    v = [x * x - 3 * x + c for x in X]
    one = all(a * b > 0 for a, b in zip(v, v[1:]))              # no root
    two = all(abs(x + y) <= abs(x) + abs(y) for x in range(-5, 6) for y in range(-5, 6) if x + y > 0)
    three = all(x in (1, 2) and y in (3, 4) for x, y in product((1, 2), (3, 4)))
    four = any(m * n == 7 for m in range(8) for n in range(8))
    f = {1: 'a', 2: 'b'}
    five = all(set(f.values()) <= set(g) and len({x: g[f[x]] for x in f}) == 2 for g in ({'a': 0, 'b': 5}, {'a': 1, 'b': 1, 'c': 2}))
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four, five), 1) if not t) or 'ไม่มี'
