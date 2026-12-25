"""ข้อ 16 — f(5 − x) = f(f(f(x))) = 5 − f(x); with x = 0, f(0) + f(5) = 5.

5 is ``c``. ``check`` builds f on the four numbers 0, t, c, c − t that it carries round."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = 5
VARIANTS = [{'c': 1}, {'c': 8}, {'c': -3}]


def solve(c):
    return c


def check(c):
    sums = set()
    for k in range(1, 40):
        t = Fraction(k, 7)
        if t in (0, c, Fraction(c, 2)):
            continue
        f = {0: t, t: c, c: c - t, c - t: 0}
        assert all(f[f[x]] == c - x for x in f)
        sums.add(f[0] + f[c])
    return sums.pop() if len(sums) == 1 else None
