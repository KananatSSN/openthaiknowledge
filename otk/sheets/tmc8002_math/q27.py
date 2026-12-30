"""ข้อ 27 — Only x = 2(1 − x) has a solution in (0, 1): x = 2/3 and 27x = 18.

``check`` bisects f(x) − x; s is the slope 2 of both parts."""
PARAMS = {'s': 2}
ANSWER = 18
VARIANTS = [{'s': 1.25}]


def solve(s=2):
    return 27 * s / (1 + s)


def check(s=2):
    def f(x):
        return s * x if x <= 0.5 else s * (1 - x)
    lo, hi = 0.5, 1.0
    assert all(f(k / 100) != k / 100 for k in range(1, 51))
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if f(x) > x else (lo, x)
    return round(27 * lo, 9)
