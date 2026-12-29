"""ข้อ 28 — Q₃ is at place 12.75: 15 + 0.75·3 = 17.25; the median is (10 + 11)/2 = 10.5; the difference is 6.75.

The answer sheet agrees with places r(n + 1)/4. ``check`` uses the statistics module."""
import statistics
from fractions import Fraction

PARAMS = {'data': (3, 5, 5, 5, 8, 10, 10, 10, 11, 12, 15, 15, 18, 20, 20, 20)}
ANSWER = 6.75
VARIANTS = [{'data': (3, 5, 5, 5, 8, 10, 10, 10, 11, 12, 15, 16, 18, 20, 20, 20)},
            {'data': (1, 2, 4, 5, 8, 9, 10, 10, 12, 12, 15, 15, 19, 20, 21, 22)},
            {'data': (2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32)}]


def solve(data=(3, 5, 5, 5, 8, 10, 10, 10, 11, 12, 15, 15, 18, 20, 20, 20)):
    s = sorted(data)
    assert len(s) == 16
    q3 = s[11] + Fraction(3, 4) * (s[12] - s[11])
    return q3 - Fraction(s[7] + s[8], 2)


def check(data=(3, 5, 5, 5, 8, 10, 10, 10, 11, 12, 15, 15, 18, 20, 20, 20)):
    return statistics.quantiles(data, n=4)[2] - statistics.median(data)
