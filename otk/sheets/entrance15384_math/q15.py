"""ข้อ 15 — g(1 − x) = −x − 2, and f of that is (x + 4)/(x + 3).

``check`` puts numbers in the options."""
from fractions import Fraction as F

PARAMS = {'c': 3}                               # g(x) = x − c
ANSWER = '4'
VARIANTS = [{'c': 0}, {'c': -3}]


def solve(c=3):
    # (2 − (1 − x − c))/(1 − (1 − x − c)) = (x + c + 1)/(x + c)
    return {3: '4'}.get(c, 'ไม่มี')


def check(c=3):
    options = (lambda x: F(1 - x, 3 - x), lambda x: F(5 - x, 4 - x), lambda x: F(x + 1, x + 2), lambda x: F(x + 4, x + 3))
    out = []
    for i, o in enumerate(options, 1):
        good = True
        for x in (7, 10, 25):
            t = (1 - x) - c
            good = good and F(2 - t, 1 - t) == o(x)
        if good:
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
