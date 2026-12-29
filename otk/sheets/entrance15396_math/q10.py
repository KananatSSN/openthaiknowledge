"""ข้อ 10 — f⁻¹(2) = 4/3, and g⁻¹(4/3) = (4/3 − 7)/2 = −17/6.

``check`` looks for x with f(g(x)) = 2."""
PARAMS = {'v': 2}
ANSWER = -17 / 6
VARIANTS = [{'v': 5}]


def solve(v=2):
    return ((v + 2) / 3 - 7) / 2


def check(v=2):
    lo, hi = -100.0, 100.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 3 * (2 * x + 7) - 2 < v else (lo, x)
    return lo
