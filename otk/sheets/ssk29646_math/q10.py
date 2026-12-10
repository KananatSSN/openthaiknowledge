"""ข้อ 1.10 — four days of the first two do 4(1/10 + 1/8) = 9/10; Bowon finishes the last tenth in 1.5 days: 5½ days.

The answer is the total days. ``check`` steps quarter days."""

from fractions import Fraction

PARAMS = {'a': 10, 'b': 8, 'c': 15, 'first': 4}
ANSWER = 5.5
VARIANTS = [{'c': 20}, {'first': 3}, {'a': 12, 'b': 6, 'c': 9, 'first': 2}]
TOL = 0.011
NOTE = 'The check steps in hundredths of a day.'


def solve(a=10, b=8, c=15, first=4):
    done = first * (Fraction(1, a) + Fraction(1, b))
    return float(first + (1 - done) * c)


def check(a=10, b=8, c=15, first=4):
    work, t = Fraction(0), Fraction(0)
    step = Fraction(1, 100)
    while work < 1:
        rate = Fraction(1, a) + Fraction(1, b) if t < first else Fraction(1, c)
        work += rate * step
        t += step
    return float(t)
