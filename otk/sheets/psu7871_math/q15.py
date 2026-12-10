"""ข้อ 15 — with t = log₂ x: t(t + 4) = 12, t = 2 or −6, so log₈ x = t/3 is at most 2/3.

The answer is the largest log₈ x. ``check`` scans x for solutions."""

PARAMS = {'k': 4, 'p': 12}
ANSWER = 2 / 3
VARIANTS = [{'k': 1}, {'p': 5}, {'k': 2, 'p': 8}]
TOL = 1e-9


def solve(k=4, p=12):
    import math
    d = k * k + 4 * p
    return (-k + math.sqrt(d)) / 2 / 3


def check(k=4, p=12):
    import math
    f = lambda t: t * (t + k) - p                    # log₂ of x^(log₂x + k) − log₂ 2^p
    ts = [-50.00037 + i * 0.001 for i in range(100001)]
    roots = []
    for lo, hi in zip(ts, ts[1:]):
        if (f(lo) > 0) != (f(hi) > 0):
            for _ in range(80):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
            x = 2 ** lo
            assert abs(math.log2(x) * (math.log2(x) + k) - p) < 1e-6
            roots.append(math.log(x, 8))
    return max(roots)
