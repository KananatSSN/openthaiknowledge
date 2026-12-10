"""ข้อ 26 — the sum of distances is least at the median 5 (value 5) and largest at the far end −3 (6 + 8 + 11 = 25): a + b = 30.

The answer is a + b on [lo, hi]. ``check`` samples the interval."""

PARAMS = {'lo': -3, 'hi': 10}
ANSWER = 30
VARIANTS = [{'lo': 0}, {'hi': 20}, {'lo': 4, 'hi': 7}]
TOL = 1e-4


def solve(lo=-3, hi=10):
    f = lambda x: abs(x - 3) + abs(x - 5) + abs(x - 8)
    cands = [lo, hi] + [p for p in (3, 5, 8) if lo <= p <= hi]
    return max(map(f, cands)) + min(map(f, cands))


def check(lo=-3, hi=10):
    f = lambda x: abs(x - 3) + abs(x - 5) + abs(x - 8)
    xs = [lo + (hi - lo) * i / 130000 for i in range(130001)]
    v = max(map(f, xs)) + min(map(f, xs))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
