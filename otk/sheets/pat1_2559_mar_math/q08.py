"""ข้อ 8 — y = 4x, and with u = 2ˣ: 4u² − 9u + 2 = 0, u = 2 (x > 0). So x = 1, y = 4 and x² + y² = 17.

The second equation is 4^(x + 1) + c = k(⁴√2)^y. ``check`` scans it for a root x > 0."""
import math

PARAMS = {'c': 2, 'k': 9}
ANSWER = 17
TOL = 1e-8
VARIANTS = [{'c': 4, 'k': 17}, {'c': 8, 'k': 33}, {'c': 1, 'k': 7}]


def solve(c, k):
    u = (k + math.sqrt(k * k - 16 * c)) / 8
    return 17 * math.log2(u) ** 2


def check(c, k):
    y_of = lambda x: 2 ** ((4 + math.log(x) / math.log(math.sqrt(2))) / 2)
    g = lambda x: 4 ** (x + 1) + c - k * 2 ** (y_of(x) / 4)
    xs = [j / 100 + 0.0003 for j in range(1, 1000)]
    found = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(70):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            found.append(a * a + y_of(a) ** 2)
    return found[0] if len(found) == 1 else None
