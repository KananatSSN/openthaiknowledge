"""ข้อ 21 — with s = a₁ + a₁₀₀ the value is 7√s − √s = 6√s; s is odd and at least 101, so s = 121: 66.

``n`` is the 100, with (n − 2)/2 a square. ``check`` tries every a₁."""
import math

PARAMS = {'n': 100}
ANSWER = 66
VARIANTS = [{'n': 20}, {'n': 10}, {'n': 34}]


def solve(n):
    k = math.isqrt((n - 2) // 2)
    r = 1
    while r * r < n + 1 or r % 2 == 0:
        r += 1
    return (k - 1) * r


def check(n):
    for a in range(1, 2000):
        run = range(a, a + n)
        v = math.sqrt(sum(run[1:-1])) - math.sqrt(run[0] + run[-1])
        if abs(v - round(v)) < 1e-9:
            return round(v)
    return None
