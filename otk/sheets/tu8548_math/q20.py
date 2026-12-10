"""ข้อ 20 — deviations from the mean sum to 0, so m = −4 and the variance is (9 + 36 + 16 + 36 + 1)/5 = 19.6: the standard deviation is
√19.6.

The answer is the variance (the standard deviation's square). ``check`` rebuilds the data from the median 13 and computes the
spread directly."""

from fractions import Fraction

PARAMS = {'devs': (3, 6, None, -6, 1), 'median': 13}
ANSWER = 19.6
VARIANTS = [{'devs': (3, 5, None, -6, 1)}, {'devs': (2, 6, None, -6, 1)}, {'devs': (4, 7, None, -5, -2)}]
TOL = 1e-9


def solve(devs=(3, 6, None, -6, 1), median=13):
    known = [d for d in devs if d is not None]
    m = -sum(known)
    v = Fraction(sum(d * d for d in known) + m * m, len(devs))
    return float(v)


def check(devs=(3, 6, None, -6, 1), median=13):
    known = [d for d in devs if d is not None]
    full = known + [-sum(known)]
    k = median - sorted(full)[2]
    xs = [k + d for d in full]
    mu = sum(xs) / len(xs)
    return sum((x - mu) ** 2 for x in xs) / len(xs)
