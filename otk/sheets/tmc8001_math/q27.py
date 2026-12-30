"""ข้อ 27 — 2(1 − x) = x gives x = 2/3 and 27x = 18 (2x = x has no solution in (0, 1)).

``check`` bisects f(x) − x on [1/2, 1); m is the 27."""
PARAMS = {'m': 27}
ANSWER = 18
VARIANTS = [{'m': 12}]


def solve(m=27):
    return m * 2 / 3


def check(m=27):
    assert all(2 * k / 100 != k / 100 for k in range(1, 51))
    lo, hi = 0.5, 1.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 * (1 - x) > x else (lo, x)
    return round(m * lo, 9)
