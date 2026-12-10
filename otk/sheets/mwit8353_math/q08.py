"""ข้อ 8 — square of side s = 16 with A, D on a circle that touches BC: the centre is r from BC on the middle line, so (s − r)² + (s/2)² = r²,
r = 5s/8 = 10 (option 2).

The answer is r. ``check`` bisects on the centre's distance from AD.
"""

PARAMS = {"s": 16.0}
ANSWER = 10.0
VARIANTS = [{"s": 8.0}, {"s": 24.0}, {"s": 1.0}]
TOL = 1e-9


def solve(s=16.0):
    return 5 * s / 8


def check(s=16.0):
    lo, hi = 0.0, s                               # x = distance of the centre from AD
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (x * x + (s / 2) ** 2) ** 0.5 < s - x else (lo, x)
    return s - lo
