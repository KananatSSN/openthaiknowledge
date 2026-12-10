"""ข้อ 1.9 — the age gap stays the same: 18x − 2x² = 3x² − (x + 4), so 5x² − 19x − 4 = 0 and x = 4: 72 + 32 = 104.

The answer is the total age. ``check`` tries whole x."""

PARAMS = {'f': 18, 's': 2, 'later_f': 3, 'later_s': 4}
ANSWER = 104
VARIANTS = [{'later_s': 30}, {'later_s': 66}, {'f': 15, 'later_s': 16}]
NOTE = 'Variants keep x whole.'


def solve(f=18, s=2, later_f=3, later_s=4):
    import math
    A, B, C = later_f + s, -(f + 1), -later_s
    d = B * B - 4 * A * C
    x = (-B + math.isqrt(d)) // (2 * A)
    assert A * x * x + B * x + C == 0
    return f * x + s * x * x


def check(f=18, s=2, later_f=3, later_s=4):
    for x in range(1, 200):
        if f * x - s * x * x == later_f * x * x - (x + later_s):
            return f * x + s * x * x
    return None
