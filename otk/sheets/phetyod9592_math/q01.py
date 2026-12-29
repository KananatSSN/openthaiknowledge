"""ข้อ 1 — A = √9 − 1 = 2 and B telescopes to −1 + 3 = 2, so A − B = 0.

``check`` adds the terms and tests the four statements."""
from math import isclose, sqrt

PARAMS = {'first': 1}
ANSWER = 'A − B = 0'
VARIANTS = [{'first': -1}]


def solve(first=1):
    A, B = 3 - 1, first * (-1 + 3)
    return 'A − B = 0' if A == B else 'A + B = 0'


def check(first=1):
    A = sum(1 / (sqrt(k) + sqrt(k + 1)) for k in range(1, 9))
    B = sum(first * (-1) ** (k + 1) / (sqrt(k) - sqrt(k + 1)) for k in range(1, 9))
    tests = {'A + B = 0': isclose(A, -B), 'A − B = 0': isclose(A, B), 'AB = −2√2': isclose(A * B, -2 * sqrt(2)),
             'A/B = √3/2': isclose(A / B, sqrt(3) / 2)}
    hits = [k for k, v in tests.items() if v]
    assert len(hits) == 1
    return hits[0]
