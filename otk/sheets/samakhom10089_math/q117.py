"""ข้อ 117 — The three logarithms x, y, z always satisfy x + y + z = xyz − 2, so a product of 0 gives −2.

``check`` finds pairs with p = log a, q = log b that give the stated product v and adds the logarithms."""
from math import log

PARAMS = {'v': 0}
ANSWER = -2
VARIANTS = [{'v': 12}]


def solve(v=0):
    # (p + q)(1 + p)(1 + q)/(pq) = p + q + (1 + q)/p + (1 + p)/q + 2
    return v - 2


def check(v=0):
    def logs(p, q):
        a, b = 10 ** p, 10 ** q
        return log(a * b) / log(10), log(10 * b) / log(a), log(10 * a) / log(b)

    def gap(p, q):
        x, y, z = logs(p, q)
        return x * y * z - v
    totals = set()
    for q in (2, 1.7, 2.3):
        ps = [k / 10 + 0.013 for k in range(-60, 80)]
        for lo, hi in zip(ps, ps[1:]):
            if lo * hi > 0 and gap(lo, q) * gap(hi, q) < 0:
                up = gap(hi, q) > 0
                for _ in range(80):
                    p = (lo + hi) / 2
                    lo, hi = (p, hi) if (gap(p, q) < 0) == up else (lo, p)
                totals.add(round(sum(logs(lo, q)), 6))
    assert len(totals) == 1
    return totals.pop()
