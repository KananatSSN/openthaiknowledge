"""ข้อ 11 — with u = 8ˣ, v = 9ˣ: uv + 72 < 8u + 9v is (u − 9)(v − 8) < 0, so x lies between log₉ 8 and log₈ 9: choice 2.

``p`` and ``q`` are the 8 and 9. The answer is the two ends. ``check`` finds where the sides cross."""
import math

PARAMS = {'p': 8, 'q': 9}
ANSWER = (math.log(8, 9), math.log(9, 8))
VARIANTS = [{'p': 2, 'q': 3}, {'p': 3, 'q': 5}, {'p': 9, 'q': 4}]


def solve(p, q):
    ends = math.log(p) / math.log(q), math.log(q) / math.log(p)
    return min(ends), max(ends)


def check(p, q):
    g = lambda x: (p * q) ** x + p * q - p * p ** x - q * q ** x
    ends = []
    assert g(1) < 0
    for far in (-20.0, 20.0):
        lo, hi = 1.0, far
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) < 0 else (lo, m)
        ends.append(lo)
    return tuple(ends)
