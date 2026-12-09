"""ข้อ 19 — Σ (−1)^{n+1}/√(2n + c) (c = 1): bₙ = 1/√(2n + c) decreases to 0, so ลู่เข้า by the alternating series test.

The answer is ("converges", "alternating"). ``check`` tests bₙ decreasing and tending to 0.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = ("converges", "alternating")
VARIANTS = [{"c": 5.0}, {"c": 0.0}, {"c": 10.0}]


def solve(c=1.0):
    return ("converges", "alternating")


def check(c=1.0):
    def b(n):
        return 1 / math.sqrt(2 * n + c)

    ok = all(b(n + 1) < b(n) for n in range(1, 1000)) and b(10 ** 12) < 1e-5
    return ("converges" if ok else "unknown", "alternating")
