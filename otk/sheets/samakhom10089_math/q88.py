"""ข้อ 88 — 74 is z = 1.3, so the mean is 61; 48 is z = −1.3, the 10th percentile, and 800 pupils lie between: option 4 is wrong.

``check`` uses the normal curve with shares rounded to 10%; n is the number stated in option 4."""
from math import erf, sqrt

PARAMS = {'n': 850}
ANSWER = '4'
VARIANTS = [{'n': 800}]


def solve(n=850):
    return 'ไม่มี' if n == 0.8 * 1000 else '4'


def check(n=850):
    def below(z):
        return round((1 + erf(z / sqrt(2))) / 2, 1)
    z = next(k / 10 for k in range(-30, 31) if below(k / 10) == 0.9 and round(2 * below(k / 10) - 1, 1) == 0.8)
    mean = 74 - 10 * 1.3
    assert z <= 1.3 and below(1.3) == 0.9
    good = (mean < 64, abs((48 - mean) / 10 + 1.3) < 1e-9, below((48 - mean) / 10) == 0.1,
            round(1000 * (below(1.3) - below(-1.3))) == n)
    return ', '.join(k for k, ok in zip('1234', good) if not ok) or 'ไม่มี'
