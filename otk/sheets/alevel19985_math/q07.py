"""ข้อ 7 — Taking log₂: x² + 2x log₂ 5 − 2 log₂ 100 = 0 has two real roots with sum −2 log₂ 5.

``base`` is the 25 and ``c`` the 100 of the paper. ``check`` finds both roots."""
import math

PARAMS = {'base': 25, 'c': 100}
ANSWER = -2 * math.log2(5)
VARIANTS = [{'base': 9}, {'c': 10}, {'base': 49, 'c': 50}]


def solve(base=25, c=100):
    return -math.log2(base)


def check(base=25, c=100):
    def gap(x):
        return x * x + x * math.log2(base) - 2 * math.log2(c)
    roots = []
    for out in (-60.0, 60.0):
        a, b = 0.0, out                          # negative at 0, positive far away
        for _ in range(100):
            mid = (a + b) / 2
            a, b = (mid, b) if gap(mid) < 0 else (a, mid)
        roots.append(a)
    return sum(roots)
