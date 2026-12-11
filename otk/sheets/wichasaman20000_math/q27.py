"""ข้อ 27 — x₁ + … + x₁₀ = 245 and x₁₀ + … + x₁₉ = 350 count x₁₀ twice, while the total is 19 · 30 = 570; so the median
x₁₀ = 245 + 350 − 570 = 25.

The answer is the median of 2m − 1 values. ``check`` builds a concrete sorted data set with those means."""

from fractions import Fraction

PARAMS = {'m': 10, 'mean_all': 30, 'mean_low': Fraction(49, 2), 'mean_high': 35}
ANSWER = 25
VARIANTS = [{'mean_high': 36}, {'m': 6, 'mean_all': 20, 'mean_low': 15, 'mean_high': 26},
            {'m': 4, 'mean_all': 10, 'mean_low': 9, 'mean_high': 11}]


def solve(m=10, mean_all=30, mean_low=Fraction(49, 2), mean_high=35):
    return m * mean_low + m * mean_high - (2 * m - 1) * mean_all


def check(m=10, mean_all=30, mean_low=Fraction(49, 2), mean_high=35):
    med = Fraction(m * mean_low + m * mean_high - (2 * m - 1) * mean_all)
    # m − 1 equal values below and above the median, sized to hit each half's mean
    low = (m * mean_low - med) / (m - 1)
    high = (m * mean_high - med) / (m - 1)
    data = [low] * (m - 1) + [med] + [high] * (m - 1)
    assert data == sorted(data) and sum(data) / len(data) == mean_all
    assert sum(data[:m]) / m == mean_low and sum(data[m - 1:]) / m == mean_high
    return data[m - 1]
