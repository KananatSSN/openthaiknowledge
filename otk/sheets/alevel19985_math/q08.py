"""ข้อ 8 — For 0 < x < 1 the inequality means 0 < 2x − 3/4 < x², so 3/8 < x and x < 1/2.

The answer gives the two ends. ``check`` finds them by halving intervals."""
import math

PARAMS = {'c': 0.75}
ANSWER = (3 / 8, 1 / 2)
VARIANTS = [{'c': 0.36}, {'c': 0.64}, {'c': 0.51}]


def solve(c=0.75):
    return (c / 2, 1 - math.sqrt(1 - c))


def check(c=0.75):
    def fits(x):
        u = 2 * x - c
        return u > 0 and math.log(u) / math.log(x) > 2
    good = [k / 4000 for k in range(1, 4000) if fits(k / 4000)]
    ends = []
    for a, b in ((good[0], good[0] - 1 / 4000), (good[-1], good[-1] + 1 / 4000)):
        for _ in range(60):
            mid = (a + b) / 2
            a, b = (mid, b) if fits(mid) else (a, mid)
        ends.append(a)
    return tuple(ends)
