"""ข้อ 33 — with t = sin x + cos x and p = sin x cos x = (t² − 1)/2: t/p = 3/4 gives t = −1/3 (t = 3 is too big), p = −4/9, and
sin x tan x + cos x cot x = (t³ − 3pt)/p = 13/12: a + b = 25.

The answer is a + b. ``k`` is cosec x + sec x. ``check`` solves for x numerically."""

from fractions import Fraction

PARAMS = {'k': (3, 4)}
ANSWER = 25
VARIANTS = [{'k': (4, 3)}, {'k': (5, 12)}, {'k': (-3, 4)}]


def solve(k=(3, 4)):
    import math
    k_ = Fraction(*k)
    # k (t² − 1)/2 = t -> k t² − 2t − k = 0
    out = set()
    for sgn in (1, -1):
        t = (2 + sgn * math.sqrt(4 + 4 * float(k_) ** 2)) / (2 * float(k_))
        if abs(t) <= math.sqrt(2):
            p = (t * t - 1) / 2
            out.add(Fraction((t ** 3 - 3 * p * t) / p).limit_denominator(10000))
    v = out.pop()
    return v.numerator + v.denominator


def check(k=(3, 4)):
    import math
    k_ = k[0] / k[1]
    f = lambda x: 1 / math.sin(x) + 1 / math.cos(x) - k_
    xs = [0.00011 + i * 0.0005 for i in range(int(2 * math.pi / 0.0005))]
    vals = set()
    for lo, hi in zip(xs, xs[1:]):
        try:
            a, b = f(lo), f(hi)
        except ZeroDivisionError:
            continue
        if (a > 0) != (b > 0) and abs(a) < 50 and abs(b) < 50:
            for _ in range(80):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
            v = math.sin(lo) * math.tan(lo) + math.cos(lo) / math.tan(lo)
            vals.add(Fraction(v).limit_denominator(10000))
    v = vals.pop() if len(vals) == 1 else None
    return v.numerator + v.denominator if v else None
