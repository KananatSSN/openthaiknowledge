"""ข้อ 6 — with u = 2ˣ: u² + 137 < 9(1 + 4u), (u − 4)(u − 32) < 0, so 2 < x < 5, inside (1, 6).

137 is ``c``. The answer is the two ends. ``check`` scans the printed inequality."""
import math

PARAMS = {'c': 137}
ANSWER = (2, 5)
TOL = 1e-7
VARIANTS = [{'c': 189}, {'c': 44}, {'c': 300}]


def solve(c):
    r = math.sqrt(18 * 18 - (c - 9))
    return math.log2(18 - r), math.log2(18 + r)


def check(c):
    g = lambda x: 2 + math.log(1 + 2 ** (x + 2), 3) - math.log(4 ** x + c, 3)
    xs = [-6 + k / 100 + 0.0003 for k in range(1500)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(70):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            ends.append(a)
    assert len(ends) == 2 and g(sum(ends) / 2) > 0
    return tuple(ends)
