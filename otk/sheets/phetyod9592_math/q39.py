"""ข้อ 39 — x + 2 = 4 − 2x at x = 2/3, where 4x + 1 is larger; f = 8/3 is the maximum and a + f(a) = 10/3.

``check`` climbs to the top of the concave function."""
PARAMS = {'c': 4}
ANSWER = 10 / 3
VARIANTS = [{'c': 7}]


def solve(c=4):
    a = (c - 2) / 3
    assert 4 * a + 1 >= a + 2
    return a + a + 2


def check(c=4):
    def f(x):
        return min(4 * x + 1, x + 2, c - 2 * x)
    lo, hi = -10.0, 10.0
    for _ in range(200):
        u, v = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (u, hi) if f(u) < f(v) else (lo, v)
    return lo + f(lo)
