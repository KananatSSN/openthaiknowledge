"""ข้อ 45 — 16 + (y − 1)² = 25 gives y = 4 or −2. a⃗ ⊥ b⃗: 6x = −12y/5, x = −8/5 or 4/5. a⃗·c⃗ = 2x + 12/5 > 0 leaves x = 4/5, y = −2.
|5a⃗ + b⃗|² = 25(16/25 + 144/25) + 40 = 200.

``len2`` is |b⃗ − c⃗|² = 25. ``check`` scans y."""
from fractions import Fraction
from math import isqrt

PARAMS = {'len2': 25}
ANSWER = 200
VARIANTS = [{'len2': 32}, {'len2': 52}, {'len2': 41}]


def solve(len2):
    t = isqrt(len2 - 16)
    out = set()
    for y in (1 + t, 1 - t):
        x = Fraction(-2 * y, 5)
        if 2 * x + Fraction(12, 5) > 0:
            out.add(25 * (x * x + Fraction(144, 25)) + 36 + y * y)
    return out.pop() if len(out) == 1 else None


def check(len2):
    out = set()
    for y in range(-60, 61):
        for k in range(-150, 151):
            a, b, c = (Fraction(k, 5), Fraction(12, 5)), (6, y), (2, 1)
            if (b[0] - c[0]) ** 2 + (b[1] - c[1]) ** 2 == len2 and a[0] * b[0] + a[1] * b[1] == 0 \
                    and a[0] * c[0] + a[1] * c[1] > 0:
                out.add((5 * a[0] + b[0]) ** 2 + (5 * a[1] + b[1]) ** 2)
    return out.pop() if len(out) == 1 else None
