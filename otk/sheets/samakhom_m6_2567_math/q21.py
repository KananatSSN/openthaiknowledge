"""ข้อ 21 — with r = |z|, |z + 5| = 6/r lies from |r − 5| to r + 5: r ≥ 1, r ≤ 2 or r ≥ 3, and r ≤ 6. 1 + 2·2 + 3·3 + 4·6 = 38.

``p`` and ``q`` are the 5 and 6. ``check`` looks along r for the ends."""
import math

PARAMS = {'p': 5, 'q': 6}
ANSWER = 38
VARIANTS = [{'q': 4}, {'q': 7}, {'p': 3, 'q': 2}]


def solve(p, q):
    root = math.sqrt(p * p + 4 * q)
    ends = [(root - p) / 2, (root + p) / 2]
    if p * p > 4 * q:
        mid = math.sqrt(p * p - 4 * q)
        ends[1:1] = [(p - mid) / 2, (p + mid) / 2]
    return sum(k * a for k, a in enumerate(ends, 1))


def check(p, q):
    def inside(r):
        V = [r * abs(r * complex(math.cos(t), math.sin(t)) + p) for t in (0, math.pi)]
        return min(V) <= q <= max(V)
    R = [0.000371 + k / 1000 for k in range(20000)]
    ends = []
    for a, b in zip(R, R[1:]):
        if inside(a) != inside(b):
            left = inside(a)
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if inside(m) == left else (a, m)
            ends.append(a)
    return sum(k * a for k, a in enumerate(ends, 1))
