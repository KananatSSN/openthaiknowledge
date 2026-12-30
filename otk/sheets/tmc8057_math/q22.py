"""ข้อ 22 — f + g = 5 − x on [−3, 2] has the range [3, 8]; f − g = 5x − 3 has 26 whole values; f/g leaves out x = 4/3: only 1 holds.

``check`` tabulates the functions; n is the number claimed in statement 2."""
from fractions import Fraction

PARAMS = {'n': 25}
ANSWER = '1'
VARIANTS = [{'n': 26}]


def solve(n=25):
    return '1, 2' if n == 26 else '1'


def check(n=25):
    xs = [Fraction(k, 30) for k in range(-300, 301) if -6 <= Fraction(k, 30) <= 2 and -3 <= Fraction(k, 30) <= 5]
    f, g = (lambda x: 2 * x + 1), (lambda x: 4 - 3 * x)
    total = [f(x) + g(x) for x in xs]
    whole = {f(x) - g(x) for x in xs if (f(x) - g(x)).denominator == 1}
    good = (max(xs) < min(total) or max(total) < min(xs), len(whole) == n, xs == [x for x in xs if g(x) != 0])
    return ', '.join(k for k, ok in zip('123', good) if ok)
