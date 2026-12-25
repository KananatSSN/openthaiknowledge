"""ข้อ 33 — z = x + yi: y = −3 and 2√(x² + 9) = 3x − 2, so 5x² − 12x − 32 = 0 with 3x > 2, x = 4. |z|² = 25 and |w|² = 25·2/5 = 10.

The right side is 9i − ``c``. ``check`` scans x in the printed equation."""
import math

PARAMS = {'c': 2}
ANSWER = 10
TOL = 1e-6
VARIANTS = [{'c': 6}, {'c': -3}, {'c': 0}]


def solve(c):
    x = (3 * c + math.sqrt(9 * c * c - 5 * (c * c - 36))) / 5        # 5x² − 6cx + c² − 36 = 0
    assert 3 * x >= c
    return (x * x + 9) * 2 / 5


def check(c):
    g = lambda z: 2 * abs(z) - 3 * z - 9j + c
    total = 0
    xs = [-50.0013 + k / 100 for k in range(10000)]
    for a, b in zip(xs, xs[1:]):
        if g(a - 3j).real * g(b - 3j).real < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m - 3j).real * g(a - 3j).real > 0 else (a, m)
            assert abs(g(a - 3j)) < 1e-6
            total += abs((1 + 1j) * (a - 3j) / (2 + 1j)) ** 2
    return total
