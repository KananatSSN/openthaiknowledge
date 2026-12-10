"""ข้อ 3 — for a < 0 both terms equal 5 − a, so 2(5 − a) = 15 and a = −5/2, which lies in [−4, −2).

The answer is the option interval (lo, hi) holding a. ``check`` finds a by bisection."""

from fractions import Fraction

OPTIONS = ((-10, -8), (-8, -6), (-6, -4), (-4, -2), (-2, 0))
PARAMS = {'p': 5, 'rhs': 15}
ANSWER = (-4, -2)
VARIANTS = [{'rhs': 20}, {'rhs': 26}, {'p': 2, 'rhs': 22}]


def _pick(a):
    hits = [o for o in OPTIONS if o[0] <= a < o[1]]
    return hits[0] if len(hits) == 1 else None


def solve(p=5, rhs=15):
    return _pick(p - Fraction(rhs, 2))


def check(p=5, rhs=15):
    f = lambda a: abs(p - a) + abs(a - p) - rhs      # decreasing on a < 0
    lo, hi = -1e4, 0.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return _pick(hi)
