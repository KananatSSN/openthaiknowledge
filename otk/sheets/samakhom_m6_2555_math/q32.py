"""ข้อ 32 — the condition is x > y > 1 or 0 < y < x < 1. In whole numbers u = 2x, v = 2y: u > v ≥ 3 with u + v ≤ 2554, 1,624,350 pairs.

``limit`` is the 2555. ``check`` evaluates the logarithms and finds, for each v, where u starts to fit."""
import math

PARAMS = {'limit': 2555}
ANSWER = 1624350
VARIANTS = [{'limit': 10}, {'limit': 100}, {'limit': 501}]


def solve(limit):
    return sum(limit - 1 - 2 * v for v in range(3, (limit - 1) // 2 + 1))


def check(limit):
    def fits(u, v):
        x, y = u / 2, v / 2
        if x == 1 or y == 1:
            return False
        inner = math.log(x) / math.log(y)
        return inner > 0 and math.log(inner) / math.log(x) > 0
    total = 0
    for v in range(1, limit):
        top = limit - 1 - v                               # the largest u
        total += sum(fits(u, v) for u in (1, 2) if u <= top)
        if top < 3 or not fits(top, v):
            continue
        lo, hi = 2, top
        while hi - lo > 1:
            m = (lo + hi) // 2
            lo, hi = (lo, m) if fits(m, v) else (m, hi)
        total += top - hi + 1
    return total
