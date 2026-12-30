"""ข้อ 25 — x − 33 = 12² gives 177; (2 − x)² = x + 10 with x < 2 gives −1: the sum is 176.

``check`` bisects both equations; r is the right side 2 of the first one."""
from math import log

PARAMS = {'r': 2}
ANSWER = 176
VARIANTS = [{'r': 1}]


def solve(r=2):
    return 33 + 12 ** r - 1


def check(r=2):
    def zero(f, lo, hi):
        up = f(hi) > 0
        for _ in range(200):
            x = (lo + hi) / 2
            lo, hi = (lo, x) if (f(x) > 0) == up else (x, hi)
        return lo
    first = zero(lambda x: log(x - 33) / log(2) / (2 + log(3) / log(2)) - r, 33 + 1e-9, 5000)
    # 2 log(2 − x) − log(x + 10) falls all the way from −10 to 2
    second = zero(lambda x: log(x + 10) - 2 * log(2 - x), -10 + 1e-12, 2 - 1e-12)
    return round(first + second, 6)
