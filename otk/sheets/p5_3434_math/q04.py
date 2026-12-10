"""ข้อ 4 — 3 1/2 + 2 1/7 = 5 9/14 < 5 n/7 needs n/7 > 9/14, so n > 4.5; with n/7 the proper fraction part of a mixed number (n < 7) and n even, n = 6 and the sum is 6 (option 1).

The stem does not print n < 7; the solver reads 5 n/7 as a mixed number, whose fraction part is proper, as the key does. The answer is the sum of the even n in 1…den − 1 that satisfy the inequality. ``check`` compares in integers over the common denominator 14·den."""

from fractions import Fraction

PARAMS = {'x': (3, 1, 2), 'y': (2, 1, 7), 'w': 5, 'den': 7}
ANSWER = 6
VARIANTS = [{'y': (2, 1, 14), 'den': 14}, {'x': (2, 1, 2)}, {'x': (3, 1, 3), 'y': (1, 1, 9), 'w': 4, 'den': 9}]


def solve(x=(3, 1, 2), y=(2, 1, 7), w=5, den=7):
    s = x[0] + Fraction(x[1], x[2]) + y[0] + Fraction(y[1], y[2])
    return sum(n for n in range(1, den) if n % 2 == 0 and s < w + Fraction(n, den))


def check(x=(3, 1, 2), y=(2, 1, 7), w=5, den=7):
    t = 0
    left = (x[0] * x[2] + x[1]) * y[2] * den + (y[0] * y[2] + y[1]) * x[2] * den
    for n in range(2, den, 2):
        if left < (w * den + n) * x[2] * y[2]:
            t += n
    return t
