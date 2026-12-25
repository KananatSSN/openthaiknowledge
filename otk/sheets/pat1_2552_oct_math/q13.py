"""ข้อ 13 — (u + v)·(u − v) = 0 gives |u| = |v|; then (u + 2v)·(2u − v) = 2|u|² − 2|v|² = 0. Both are right.

In general u + kv is perpendicular to u − kv, and ข asks about u + pv and qu − v. The answer is (ก, ข). ``check`` uses coordinates."""
from fractions import Fraction

PARAMS = {'k': 1, 'p': 2, 'q': 2}
ANSWER = (True, True)
VARIANTS = [{'p': 3}, {'k': 2}, {'k': 2, 'p': 8}]


def solve(k, p, q):
    return k * k == 1, q * k * k == p


def check(k, p, q):
    v = (3, 4)
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1]
    mix = lambda a, s, b, t: (s * a[0] + t * b[0], s * a[1] + t * b[1])
    t = next(t for t in (Fraction(n, 4) for n in range(1, 100))
             if dot(mix((-4, 3), t, v, k), mix((-4, 3), t, v, -k)) == 0)
    u = (-4 * t, 3 * t)
    return dot(u, u) == dot(v, v), dot(mix(u, 1, v, p), mix(u, q, v, -1)) == 0
