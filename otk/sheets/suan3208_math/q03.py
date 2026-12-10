"""ข้อ 3 — 2/7 < 3/10 < 11/35 < 7/20 (option 3).

The answer is the option in increasing order. ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'opts': (((2, 7), (7, 20), (3, 10), (11, 35)), ((2, 7), (3, 10), (7, 20), (11, 35)), ((2, 7), (3, 10), (11, 35), (7, 20)), ((3, 10), (2, 7), (11, 35), (7, 20)))}
ANSWER = 3
VARIANTS = [{'opts': (((1, 2), (2, 3)), ((2, 3), (1, 2)))}, {'opts': (((3, 4), (1, 2)), ((2, 3), (1, 2)), ((1, 2), (3, 4)))}, {'opts': (((1, 3), (1, 2), (2, 3)),)}]


def solve(opts=(((2, 7), (7, 20), (3, 10), (11, 35)), ((2, 7), (3, 10), (7, 20), (11, 35)), ((2, 7), (3, 10), (11, 35), (7, 20)), ((3, 10), (2, 7), (11, 35), (7, 20)))):
    ok = [i + 1 for i, o in enumerate(opts) if all(Fraction(*a) < Fraction(*b) for a, b in zip(o, o[1:]))]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(opts=(((2, 7), (7, 20), (3, 10), (11, 35)), ((2, 7), (3, 10), (7, 20), (11, 35)), ((2, 7), (3, 10), (11, 35), (7, 20)), ((3, 10), (2, 7), (11, 35), (7, 20)))):
    ok = [i + 1 for i, o in enumerate(opts) if all(a[0] * b[1] < b[0] * a[1] for a, b in zip(o, o[1:]))]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
