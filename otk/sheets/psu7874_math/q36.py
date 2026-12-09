"""ข้อ 36 — 4 from [−2, 0], 1/ln 2 from 2ˣ on [0, 1] and 2 − 1/ln 2 from log₂ x on [1, 2]: total 6.

The answer is the integral. ``lo``, ``hi`` are the limits. ``check`` integrates numerically."""

PARAMS = {'lo': -2, 'hi': 2}
ANSWER = 6.0
VARIANTS = [{'lo': -1}, {'hi': 4}, {'lo': -3, 'hi': 8}]
TOL = 1e-6


def solve(lo=-2, hi=2):
    import math
    ln2 = math.log(2)
    left = 2 * (0 - lo)
    mid = 1 / ln2
    right = ((hi * math.log(hi) - hi) - (1 * 0 - 1)) / ln2
    return left + mid + right


def check(lo=-2, hi=2):
    import math
    f = lambda x: 2.0 if x <= 0 else (2 ** x if x < 1 else math.log2(x))
    total = 0.0
    for a, b in ((lo, 0), (0, 1), (1, hi)):
        n = 20000
        h = (b - a) / n
        total += sum(f(a + (i + 0.5) * h) for i in range(n)) * h
    return total
