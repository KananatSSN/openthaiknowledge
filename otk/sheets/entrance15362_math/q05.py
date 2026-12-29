"""ข้อ 5 — b = 2i + 6j and a − b = 2i − 8j; c is along 4i + j with length 2√17.

``check`` tries whole components."""
from math import sqrt

PARAMS = {'a': (4, -2), 's': (6, 4), 'sq': 68}
ANSWER = 10
VARIANTS = [{'sq': 153}, {'a': (5, -1), 's': (6, 6), 'sq': 20}]


def solve(a=(4, -2), s=(6, 4), sq=68):
    d = 2 * a[0] - s[0], 2 * a[1] - s[1]
    return (abs(d[0]) + abs(d[1])) * sqrt(sq / (d[0] ** 2 + d[1] ** 2))


def check(a=(4, -2), s=(6, 4), sq=68):
    b = s[0] - a[0], s[1] - a[1]
    return next(x + y for x in range(1, 100) for y in range(1, 100)
                if x * x + y * y == sq and x * (a[0] - b[0]) + y * (a[1] - b[1]) == 0)
