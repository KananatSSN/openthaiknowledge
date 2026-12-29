"""ข้อ 13 — a² + ab + b² = 19x² with b = a − x gives a² − ax − 6x² = 0: a = 3x or a = −2x.

``check`` tries a/x among the integers."""
from math import isqrt

PARAMS = {'k': 19}
ANSWER = 'a = 3x หรือ a = −2x'
VARIANTS = [{'k': 37}]


def solve(k=19):
    # 3t² − 3t + 1 = k
    root = isqrt(1 + 4 * (k - 1) // 3)
    return f'a = {(1 + root) // 2}x หรือ a = −{(root - 1) // 2}x'


def check(k=19):
    hits = [t for t in range(-50, 51) if t ** 3 - (t - 1) ** 3 == k]
    assert len(hits) == 2
    return f'a = {max(hits)}x หรือ a = −{-min(hits)}x'
