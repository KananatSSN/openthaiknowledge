"""ข้อ 5 — with t = log_a b: 2 + 2/t = 9/(1 + t), 2t² − 5t + 2 = 0, t = 2 or ½. The value is 5t + 2/t + ½: 11.5 or 7, so the
greatest is 11.5.

9 is ``k`` (> 8) and the 5 of b⁵ is ``m``. ``check`` fixes a = 3 and scans the printed equation for b."""
import math

PARAMS = {'k': 9, 'm': 5}
ANSWER = 11.5
TOL = 1e-6
VARIANTS = [{'k': 10}, {'m': 1}, {'k': 12, 'm': 3}]


def solve(k, m):
    d = math.sqrt((k - 4) ** 2 - 16)
    return max(m * t + 2 / t + 0.5 for t in ((k - 4 + d) / 4, (k - 4 - d) / 4))


def check(k, m):
    a, lg = 3.0, math.log
    g = lambda s: lg(4) / lg(a) + lg(4) / s - k * lg(2) / (lg(a) + s)            # s = ln b
    xs = [0.02 + j / 200 for j in range(4000)]
    best = []
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(60):
                mid = (p + q) / 2
                p, q = (mid, q) if g(mid) * g(p) > 0 else (p, mid)
            b = math.exp(p)
            best.append(lg(a * b ** m) / lg(a) + lg(a * a / math.sqrt(b)) / lg(b))
    return max(best)
