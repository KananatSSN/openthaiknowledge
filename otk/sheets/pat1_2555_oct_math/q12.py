"""ข้อ 12 — with t = 9ˣ: 3t + 81/t = 244, t = 81 or 1/3, x = 2 or −½. Only (−1, 4) holds both.

244 is ``s``. The answer lists the intervals that hold A. ``check`` scans for the roots."""
from math import log, sqrt

PARAMS = {'s': 244}
ANSWER = (1,)
VARIANTS = [{'s': 36}, {'s': 32}, {'s': 84}]
ENDS = ((-1, 4), (-2, 0.5), (0, 5), (-3, 0))


def solve(s):
    root = sqrt(s * s - 972)
    A = [log((s + e * root) / 6, 9) for e in (1, -1)]
    return tuple(i for i, (u, v) in enumerate(ENDS, 1) if all(u < x < v for x in A))


def check(s):
    g = lambda x: 3 ** (1 + 2 * x) + 9 ** (2 - x) - s
    xs = [-6.00013 + k / 200 for k in range(2400)]
    A = [a for a, b in zip(xs, xs[1:]) if g(a) * g(b) < 0]
    assert len(A) == 2
    return tuple(i for i, (u, v) in enumerate(ENDS, 1) if all(u < x < v for x in A))
