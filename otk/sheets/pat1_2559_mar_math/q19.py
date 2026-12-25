"""ข้อ 19 — with v = 3^(x + 5): v² − 12v + 27 ≤ 0, 3 ≤ v ≤ 9, so A = [−4, −3] ⊂ (−5, −2).

The form is 3^(2x + 10) − k·3^(x + 6) + c ≤ 0. The answer is the two ends. ``check`` scans the printed form."""
import math

PARAMS = {'k': 4, 'c': 27}
ANSWER = (-4, -3)
TOL = 1e-7
VARIANTS = [{'k': 10, 'c': 81}, {'k': 5, 'c': 30}, {'k': 2, 'c': 5}]


def solve(k, c):
    r = math.sqrt(9 * k * k - 4 * c)
    return tuple(math.log((3 * k + s * r) / 2, 3) - 5 for s in (-1, 1))


def check(k, c):
    g = lambda x: 3 ** (2 * x + 10) - k * 3 ** (x + 6) + c
    xs = [-10 + j / 100 + 0.0003 for j in range(1500)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(70):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            ends.append(a)
    assert len(ends) == 2 and g(sum(ends) / 2) < 0
    return tuple(ends)
