"""ข้อ 7 — with d = x − y the second equation gives x + y = 2^(d/2); then (√2/3)^d = 2/9, d = 2, x + y = 2,
so x = 2, y = 0 and x² + y² = 4.

``rhs`` is 2/9. ``check`` bisects the first equation for d."""
import math

PARAMS = {'rhs': 2 / 9}
ANSWER = 4
VARIANTS = [{'rhs': 4 / 81}, {'rhs': 8 / 729}, {'rhs': 3 / math.sqrt(2)}, {'rhs': 0.5}]


def solve(rhs):
    d = math.log(rhs) / math.log(math.sqrt(2) / 3)
    return (2 ** d + d * d) / 2


def check(rhs):
    lo, hi = -30.0, 30.0
    for _ in range(100):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if 2 ** (d / 2) * 3 ** -d > rhs else (lo, d)
    s = 2 ** (lo / 2)
    x, y = (s + lo) / 2, (s - lo) / 2
    assert abs(2 * math.log2(x + y) - (x - y)) < 1e-9
    return x * x + y * y
