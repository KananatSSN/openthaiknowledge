"""ข้อ 23 — x + 1/x ≥ 0 means x > 0; 2x² − 10x + 12 ≥ 0 means x ≤ 2 or x ≥ 3; so A − B = (2, 3) ⊂ (0, 5).

B is 2x² − 3x ≥ (s − 3)x − t with s = 10, t = 12. The answer is the ends of A − B. ``check`` scans the printed
conditions and bisects both ends."""
import math

PARAMS = {'s': 10, 't': 12}
ANSWER = (2, 3)
TOL = 1e-7
VARIANTS = [{'s': 12}, {'t': 8}, {'s': 7, 't': -4}]


def solve(s, t):
    r = math.sqrt(s * s - 8 * t)
    return max(0, (s - r) / 4), (s + r) / 4


def check(s, t):
    member = lambda x: x != 0 and x + 1 / x >= 0 and not 2 * x * x - 3 * x >= (s - 3) * x - t
    xs = [-10 + i / 100 + 0.0013 for i in range(3000)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if member(a) != member(b):
            left = member(a)
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if member(m) == left else (a, m)
            ends.append(b if not left else a)
    return tuple(ends) if len(ends) == 2 else None
