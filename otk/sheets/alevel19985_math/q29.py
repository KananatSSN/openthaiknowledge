"""ข้อ 29 — x + y + z = 3 with mode 1 makes the data −6, 1, 1, 1, 3, whose variance is (36 + 3 + 9)/5 = 9.6.

``check`` tries whole numbers in order."""
import statistics
from fractions import Fraction

PARAMS = {'low': -6, 'high': 3, 'mode': 1}
ANSWER = 9.6
VARIANTS = [{'high': 4}, {'low': -7}, {'low': -9, 'high': 5}]


def solve(low=-6, high=3, mode=1):
    other = -low - high - 2 * mode               # two of x, y, z are the mode
    return Fraction(low ** 2 + high ** 2 + 2 * mode ** 2 + other ** 2, 5)


def check(low=-6, high=3, mode=1):
    span = range(low, high + 1)
    data, = [d for x in span for y in span for z in span
             if x <= y <= z and sum(d := (low, x, y, z, high)) == 0 and statistics.multimode(d) == [mode]]
    return statistics.pvariance([Fraction(v) for v in data])
