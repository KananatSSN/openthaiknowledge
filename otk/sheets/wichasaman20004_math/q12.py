"""ข้อ 12 — |x − 2| = 1 gives 1, 3 and |2x − 1| = 2 gives 3/2, −1/2: the sum is 5.

The answer is the sum of the distinct solutions of (|x − p| − q)(|rx − s| − t) = 0. ``check`` scans for roots."""

from fractions import Fraction

PARAMS = {'p': 2, 'q': 1, 'r': 2, 's': 1, 't': 2}
ANSWER = 5
VARIANTS = [{'q': 0}, {'p': 3, 'q': 2, 'r': 1, 's': 5, 't': 1}, {'t': -1}]


def solve(p=2, q=1, r=2, s=1, t=2):
    xs = set()
    if q >= 0:
        xs |= {Fraction(p + q), Fraction(p - q)}
    if t >= 0:
        xs |= {Fraction(s + t, r), Fraction(s - t, r)}
    return sum(xs)


def check(p=2, q=1, r=2, s=1, t=2):
    f = lambda x: (abs(x - p) - q) * (abs(r * x - s) - t)
    return sum(x for x in (Fraction(k, 12) for k in range(-1200, 1201)) if f(x) == 0)
