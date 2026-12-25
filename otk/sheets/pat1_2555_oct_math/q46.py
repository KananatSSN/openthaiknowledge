"""ข้อ 46 — the other two add to 135 and (max − min)/135 = 0.2, a range of 27: 54, 60, 81. The mean is 65 and the variance is (121 + 25 + 256)/3 = 134.

``total``, ``med`` and ``coef`` are the 195, 60 and 0.2. ``check`` tries the smallest number."""
from fractions import Fraction

PARAMS = {'total': 195, 'med': 60, 'coef': Fraction(1, 5)}
ANSWER = 134
VARIANTS = [{'total': 180}, {'coef': Fraction(1, 3)}, {'total': 30, 'med': 10}]


def solve(total, med, coef):
    s = total - med
    low, high = s * (1 - coef) / 2, s * (1 + coef) / 2
    mean = Fraction(total, 3)
    return sum((v - mean) ** 2 for v in (low, med, high)) / 3


def check(total, med, coef):
    for k in range(0, 2 * med):
        low = Fraction(k, 2)
        high = total - med - low
        if low < med < high and high - low == coef * (high + low):
            return (low * low + med * med + high * high) / 3 - Fraction(total, 3) ** 2
    return None
