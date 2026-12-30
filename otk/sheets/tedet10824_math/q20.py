"""ข้อ 20 — The missing bars are 20 and 12, so the 20th longest lies in 80–100.

``check`` lists the 50 visitors; r is the rank 20."""
from fractions import Fraction

PARAMS = {'r': 20}
ANSWER = 180
VARIANTS = [{'r': 30}]


def solve(r=20):
    b = Fraction(50 - 8 - 9 - 1 + 4, 3)
    bars = {120: 1, 100: 9, 80: b, 60: 2 * b - 4, 40: 8}
    for low, n in bars.items():
        r -= n
        if r <= 0:
            return 2 * low + 20
    return None


def check(r=20):
    a, b = next((a, b) for a in range(50) for b in range(50) if a + b == 32 and a == 2 * b - 4)
    people = [40] * 8 + [60] * a + [80] * b + [100] * 9 + [120]
    low = people[-r]
    return low + low + 20

