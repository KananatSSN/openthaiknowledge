"""ข้อ 1.3 — ab = 5 with a < b gives a = 1, b = 5, and (5 + 15)/d = 10 gives d = 2: the options are −73, 15, 85 and 10, so d − bc is
least (option 1).

The answer is the option. ``check`` tries every a, b, d."""

from fractions import Fraction

PARAMS = {'ab': 5, 'c': 15, 'q': 10}
ANSWER = 1
VARIANTS = [{'q': 4}, {'c': 25}, {'ab': 7, 'q': 11}]


def solve(ab=5, c=15, q=10):
    a, b = 1, ab
    d = Fraction(ab + c, q)
    opts = [d - b * c, b * (a + d), (c + d) * b, ab + Fraction(c, 3)]
    return opts.index(min(opts)) + 1


def check(ab=5, c=15, q=10):
    for a in range(1, 50):
        for b in range(a + 1, 50):
            for d in range(1, 50):
                if a * b == ab and (a * b + c) == q * d:
                    opts = [d - b * c, b * (a + d), (c + d) * b, a * b + c / 3]
                    return opts.index(min(opts)) + 1
    return None
