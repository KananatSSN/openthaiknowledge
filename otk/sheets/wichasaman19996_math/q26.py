"""ข้อ 26 — without the top score the total is 20 · 11 = 220, without the lowest 20 · 11.8 = 236, so the
range is 236 − 220 = 16.

The answer is the range of n scores. ``check`` picks a total and recovers both extremes."""

from fractions import Fraction

PARAMS = {'n': 21, 'mean_no_top': 11, 'mean_no_low': Fraction(59, 5)}
ANSWER = 16
VARIANTS = [{'mean_no_low': 12}, {'n': 31, 'mean_no_top': 14, 'mean_no_low': Fraction(29, 2)},
            {'n': 11, 'mean_no_top': Fraction(13, 2), 'mean_no_low': 7}]


def solve(n=21, mean_no_top=11, mean_no_low=Fraction(59, 5)):
    return (n - 1) * (mean_no_low - mean_no_top)


def check(n=21, mean_no_top=11, mean_no_low=Fraction(59, 5)):
    total = 1000                                     # any total: it cancels
    top = total - (n - 1) * mean_no_top
    low = total - (n - 1) * mean_no_low
    return top - low
