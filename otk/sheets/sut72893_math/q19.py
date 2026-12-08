"""ข้อ 19 — x = tan z เปลี่ยน ∫₁^∞ เป็น ∫_a^b: a = arctan 1 = π/4, b = π/2, b − a = π/4.

``check`` bisects tan z = l on (−π/2, π/2) and takes the limit of arctan at large x numerically.
"""

import math

PARAMS = {"l": 1.0}
ANSWER = math.pi / 4
VARIANTS = [{"l": 0.0}, {"l": math.sqrt(3)}, {"l": -1.0}]
TOL = 1e-9


def solve(l=1.0):  # noqa: E741
    return math.pi / 2 - math.atan(l)


def check(l=1.0):  # noqa: E741
    lo, hi = -math.pi / 2 + 1e-15, math.pi / 2 - 1e-15
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.tan(mid) < l else (lo, mid)
    a = (lo + hi) / 2
    lo, hi = 0.0, math.pi / 2 - 1e-15
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.tan(mid) < 1e15 else (lo, mid)
    return round((lo + hi) / 2 - a, 12)
