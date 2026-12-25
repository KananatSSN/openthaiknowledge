"""ข้อ 38 — (50 + a)/2 = 51 gives a = 52; the maths mean is 376/8 = 47 and the English mean 10 + 2.5 · 47 = 127.5: 174.5.

y = c + mx. ``check`` tries a = 1, 2, … and averages both lists."""
from fractions import Fraction

PARAMS = {'low': (25, 32, 48, 50), 'steps': (0, 3, 4, 6), 'median': 51, 'c': 10, 'm': Fraction(5, 2)}
ANSWER = Fraction(349, 2)
VARIANTS = [{'median': 53}, {'c': 4, 'm': 2}, {'low': (20, 30, 40, 44), 'median': 46}]


def solve(low, steps, median, c, m):
    a = 2 * median - low[-1]
    mean = Fraction(sum(low) + 4 * a + sum(steps), 8)
    return mean + c + m * mean


def check(low, steps, median, c, m):
    for a in range(low[-1], 200):
        xs = sorted([*low, *(a + s for s in steps)])
        if Fraction(xs[3] + xs[4], 2) == median:
            ys = [c + m * x for x in xs]
            return Fraction(sum(xs), 8) + sum(ys) / 8
    return None
