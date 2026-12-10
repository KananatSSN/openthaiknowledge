"""ข้อ 14 — with u = 2ˣ: 2u² + u − 1 = 0, so u = 1/2 and x = −1, which lies in (−2, 0].

The answer is the option interval (lo, hi] holding the root of 4^(x + 1/2) + k·2ˣ − c = 0. ``check``
bisects on x."""

import math

OPTIONS = ((-4, -2), (-2, 0), (0, 2), (2, 4), (4, 6))
PARAMS = {'k': 1, 'c': 1}
ANSWER = (-2, 0)
VARIANTS = [{'c': 10}, {'k': 7, 'c': 4}, {'c': 600}]


def _pick(x):
    hits = [o for o in OPTIONS if o[0] < x <= o[1]]
    return hits[0] if len(hits) == 1 else None


def solve(k=1, c=1):
    u = (-k + math.sqrt(k * k + 8 * c)) / 4           # 2u² + ku − c = 0
    return _pick(math.log2(u))


def check(k=1, c=1):
    f = lambda x: 4 ** (x + 0.5) + k * 2 ** x - c     # increasing
    lo, hi = -50.0, 20.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return _pick(lo)
