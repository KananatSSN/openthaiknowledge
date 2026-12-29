"""ข้อ 30 — the three averages are equal, at the fifth decile.

``check`` finds the deciles of a normal curve."""
from math import erf, sqrt

PARAMS = {'low': 2.5, 'high': 7.5}
ANSWER = '4'
VARIANTS = [{'low': 6}]


def solve(low=2.5, high=7.5):
    return '4' if low < 5 < high else '1, 2, 3, 4'


def check(low=2.5, high=7.5):
    def score(d):
        a, b = -10.0, 10.0
        for _ in range(100):
            m = (a + b) / 2
            a, b = (m, b) if (1 + erf(m / sqrt(2))) / 2 < d / 10 else (a, m)
        return a
    mean = median = mode = 0
    inside = [score(low) < v < score(high) for v in (mean, median, mode)]
    return ', '.join(str(i) for i, t in enumerate((*inside, median < mean < mode), 1) if not t)
