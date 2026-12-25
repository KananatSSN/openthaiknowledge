"""ข้อ 4 — dividing by 4ˣ, u = (3/2)ˣ satisfies 3u² − 5u + 2 ≤ 0, so 2/3 ≤ u ≤ 1 and −1 ≤ x ≤ 0 ⊂ (−2, 1) ∪ (3, ∞).

The form is c·4ˣ + d·9ˣ ≤ b·6ˣ; the answer is the two ends. ``check`` scans the printed form and bisects."""
import math

PARAMS = {'c': 2, 'd': 3, 'b': 5}
ANSWER = (-1, 0)
TOL = 1e-7
VARIANTS = [{'b': 7}, {'c': 3, 'd': 2}, {'c': 1, 'd': 1, 'b': 3}]


def solve(c, d, b):
    r = math.sqrt(b * b - 4 * c * d)
    return tuple(math.log((b + s * r) / (2 * d)) / math.log(1.5) for s in (-1, 1))


def check(c, d, b):
    g = lambda x: b * 6 ** x - c * 4 ** x - d * 9 ** x
    ends = []
    xs = [-8 + i / 50 + 0.0007 for i in range(800)]
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            ends.append(p)
    assert len(ends) == 2 and g(sum(ends) / 2) > 0
    return tuple(ends)
