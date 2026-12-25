"""ข้อ 4 — with u = √(x² − 3x + 4): u² + u > 6, so u > 2 and x² − 3x > 0: A = (−∞, 0) ∪ (3, ∞).

The constants are ``c`` (under the root) and ``d``. The answer is the two ends of the gap. ``check`` scans the inequality."""
import math

PARAMS = {'c': 4, 'd': 2}
ANSWER = (0, 3)
TOL = 1e-7
VARIANTS = [{'c': 5, 'd': 1}, {'d': 8}, {'c': 6, 'd': 14}]


def solve(c, d):
    u = (-1 + math.sqrt(1 + 4 * (c + d))) / 2
    r = math.sqrt(9 - 4 * (c - u * u))
    return (3 - r) / 2, (3 + r) / 2


def check(c, d):
    g = lambda x: x * x + math.sqrt(x * x - 3 * x + c) - 3 * x - d
    xs = [-20.0037 + k / 100 for k in range(4001)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            ends.append(a)
    assert g(xs[0]) > 0 and g(xs[-1]) > 0
    return tuple(ends)
