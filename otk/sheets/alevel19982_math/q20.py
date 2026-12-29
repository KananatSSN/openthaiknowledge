"""ข้อ 20 — The mode is 60; the median is 67.5, not 75; the lower fence is 60 − 1.5·20 = 30, so 50 is no outlier.

The answer lists the correct statements. Quartiles stand at r(n + 1)/4.
``check`` writes out the 200 scores."""
import statistics
from fractions import Fraction

PARAMS = {'freq': (2, 10, 48, 40, 24, 20, 20, 16, 10, 6, 4)}
ANSWER = 'ก'
VARIANTS = [{'freq': (2, 10, 48, 20, 10, 40, 30, 16, 14, 6, 4)},
            {'freq': (2, 3, 8, 8, 10, 60, 50, 30, 15, 10, 4)},
            {'freq': (1, 2, 60, 58, 40, 20, 10, 4, 3, 1, 1)}]


def solve(freq=(2, 10, 48, 40, 24, 20, 20, 16, 10, 6, 4)):
    scores, n = range(50, 101, 5), sum(freq)

    def nth(k):
        for s, f in zip(scores, freq):
            if k <= f:
                return s
            k -= f

    def quartile(r):
        whole, part = divmod(Fraction(r * (n + 1), 4), 1)
        return nth(whole) + part * (nth(whole + 1) - nth(whole))
    q1, q2, q3 = map(quartile, (1, 2, 3))
    mode = scores[freq.index(max(freq))]
    return ', '.join(k for k, t in (('ก', mode == 60), ('ข', q2 == 75),
                                    ('ค', 50 < q1 - Fraction(3, 2) * (q3 - q1))) if t) or 'ไม่มี'


def check(freq=(2, 10, 48, 40, 24, 20, 20, 16, 10, 6, 4)):
    data = [s for s, f in zip(range(50, 101, 5), freq) for _ in range(f)]
    q1, q2, q3 = statistics.quantiles(data, n=4)
    return ', '.join(k for k, t in (('ก', statistics.mode(data) == 60), ('ข', q2 == 75),
                                    ('ค', min(data) < q1 - 1.5 * (q3 - q1))) if t) or 'ไม่มี'
