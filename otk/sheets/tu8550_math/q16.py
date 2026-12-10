"""ข้อ 16 — with class midpoints 7, 12, 17, 22, 27: (28 + 12a + 119 + 198 + 135)/(25 + a) = 18 gives a = 5.

The answer is a. ``check`` tries a."""

from fractions import Fraction

PARAMS = {'mids': (7, 12, 17, 22, 27), 'f': (4, None, 7, 9, 5), 'mean': 18}
ANSWER = 5
VARIANTS = [{'mean': 17}, {'f': (4, None, 7, 9, 13)}, {'mean': 16}]


def solve(mids=(7, 12, 17, 22, 27), f=(4, None, 7, 9, 5), mean=18):
    i = f.index(None)
    s = sum(m * k for m, k in zip(mids, f) if k is not None)
    n = sum(k for k in f if k is not None)
    v = Fraction(mean * n - s, mids[i] - mean)
    return int(v) if v.denominator == 1 else float(v)


def check(mids=(7, 12, 17, 22, 27), f=(4, None, 7, 9, 5), mean=18):
    i = f.index(None)
    for a in range(0, 1000):
        g = list(f)
        g[i] = a
        if sum(m * k for m, k in zip(mids, g)) == mean * sum(g):
            return a
    return None
