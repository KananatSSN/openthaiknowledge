"""ข้อ 3 — IC = TM = (1 + √3)² = 4 + 2√3, so the product is (3 + 2√3)(5 + 2√3) = 27 + 16√3 and 27 + 16 + 3 = 46.

``check`` chooses a common ratio and computes; p is the 3."""
from math import sqrt

PARAMS = {'p': 3}
ANSWER = 46
VARIANTS = [{'p': 5}]


def solve(p=3):
    # (r² − 1)(r² + 1) = r⁴ − 1 with r² = 1 + p + 2√p
    return (1 + p) ** 2 + 4 * p - 1 + 4 * (1 + p) + p


def check(p=3):
    found = set()
    for q in (0.7, 1.9):                                    # the common ratio
        r = 1 + sqrt(p)
        T = q * r
        i, M = q * T, r / q
        C = M / q
        v = (i * C - 1) * (T * M + 1)
        found |= {m + n + p for n in range(1, 60) for m in (round(v - n * sqrt(p)),) if m > 0 and abs(m + n * sqrt(p) - v) < 1e-9}
    assert len(found) == 1
    return found.pop()
