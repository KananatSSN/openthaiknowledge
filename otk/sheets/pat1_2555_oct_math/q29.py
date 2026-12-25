"""ข้อ 29 — cos⁴ θ − sin⁴ θ = cos 2θ has the most 1, and 3 sin θ + 4 cos θ has 5: 6.

``p`` and ``q`` are the 3 and 4. ``check`` scans θ and refines."""
import math

PARAMS = {'p': 3, 'q': 4}
ANSWER = 6
TOL = 1e-5
VARIANTS = [{'p': 5, 'q': 12}, {'p': 1, 'q': 1}, {'p': -8, 'q': 6}]


def solve(p, q):
    return 1 + math.hypot(p, q)


def check(p, q):
    angles = [k * math.pi / 5000 for k in range(10000)]
    return (max(math.cos(t) ** 4 - math.sin(t) ** 4 for t in angles)
            + max(p * math.sin(t) + q * math.cos(t) for t in angles))
