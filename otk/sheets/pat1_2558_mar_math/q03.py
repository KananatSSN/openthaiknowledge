"""ข้อ 3 — x − 1 < √(6 + x − x²) gives x < 5/2 and √(6 + x − x²) < x + 2 gives x > ½, so A = (½, 5/2) ⊂ (0, 3).

6 is ``c`` (c ≥ 6 keeps A one interval). The answer is the two ends of A. ``check`` scans the printed inequality."""
import math

PARAMS = {'c': 6}
ANSWER = (0.5, 2.5)
TOL = 1e-7
VARIANTS = [{'c': 12}, {'c': 8}, {'c': 20}]


def solve(c):
    return (-3 + math.sqrt(8 * c - 23)) / 4, (3 + math.sqrt(8 * c + 1)) / 4


def check(c):
    def holds(x):
        r = c + x - x * x
        return r >= 0 and x < math.sqrt(r) + 1 < x + 3
    xs = [-8 + k / 100 + 0.0007 for k in range(1600)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if holds(a) != holds(b):
            left = holds(a)
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if holds(m) == left else (a, m)
            ends.append(a)
    return tuple(ends)
