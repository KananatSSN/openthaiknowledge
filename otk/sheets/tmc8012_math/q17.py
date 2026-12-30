"""ข้อ 17 — x(x − 1) = 5 with x > 1 gives (1 + √21)/2.

``check`` bisects the function; v is the 32."""
from math import log2, sqrt

PARAMS = {'v': 32}
ANSWER = (1 + 21 ** 0.5) / 2
VARIANTS = [{'v': 64}]


def solve(v=32):
    return (1 + sqrt(1 + 4 * log2(v))) / 2


def check(v=32):
    lo, hi = 1.0, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 ** (x * (x - 1)) < v else (lo, x)
    return lo
