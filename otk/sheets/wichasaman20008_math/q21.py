"""ข้อ 21 — adding 3 to every score raises the mean and median by 3, leaves the mean deviation and the standard
deviation alone, and lowers the coefficient of range (max − min)/(max + min), whose denominator grows by 6. Choice 2.

The answer is the name of the one statistic that falls. ``check`` computes all five on actual data before and after."""
from fractions import Fraction
from statistics import mean, median, pstdev

NAMES = ('mean_deviation', 'coefficient_of_range', 'mean', 'median', 'standard_deviation')
PARAMS = {'data': (45, 52, 60, 61, 70, 88), 'shift': 3}
ANSWER = 'coefficient_of_range'
VARIANTS = [{'data': (10, 20, 30)}, {'data': (5, 5, 8, 12)}, {'shift': 10}]


def solve(data=(45, 52, 60, 61, 70, 88), shift=3):
    lo, hi = min(data), max(data)
    if shift <= 0 or hi == lo or lo + hi <= 0:
        return None
    return 'coefficient_of_range'          # the only statistic with the shift in a denominator


def stats(xs):
    m = mean(xs)
    return {'mean_deviation': mean(abs(x - m) for x in xs),
            'coefficient_of_range': (max(xs) - min(xs)) / (max(xs) + min(xs)),
            'mean': m, 'median': median(xs), 'standard_deviation': pstdev(xs)}


def check(data=(45, 52, 60, 61, 70, 88), shift=3):
    xs = [Fraction(x) for x in data]
    before, after = stats(xs), stats([x + shift for x in xs])
    down = [k for k in NAMES if after[k] < before[k] - 1e-12]
    return down[0] if len(down) == 1 else None
