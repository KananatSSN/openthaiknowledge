"""ข้อ 3 — a + b (ขอบเขต x ชั้นนอก) = c/2 + c = 3c/2 = 6 (c = 4). ``check`` scans the region for its x-extremes."""

from ._tri import inside

PARAMS = {"c": 4.0}
ANSWER = 6.0
VARIANTS = [{"c": 2.0}, {"c": 6.0}, {"c": 8.0}]
TOL = 1e-3


def solve(c=4.0):
    return 1.5 * c


def check(c=4.0):
    n = 800
    xs = [c * i / n for i in range(n + 1) for j in range(n + 1) if inside(c, c * i / n, c * j / n)]
    return round(min(xs) + max(xs), 3)
