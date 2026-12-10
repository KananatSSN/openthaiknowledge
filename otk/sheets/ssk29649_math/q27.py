"""ข้อ 1.27 — the exterior angle of the small triangle at OP's crossing is 16 + 32 = 48°, and MN ∥ OP carries it to x: 2x + 4 = 100.

The answer is 2x + 4. The figure is read as the transcript describes it. ``check`` uses the triangle's angle sum."""

PARAMS = {'p': 16, 'r': 32}
ANSWER = 100
VARIANTS = [{'p': 20}, {'r': 40}, {'p': 10, 'r': 25}]
NOTE = 'The figure is read as the transcript describes it.'


def solve(p=16, r=32):
    return 2 * (p + r) + 4


def check(p=16, r=32):
    third = 180 - p - r
    x = 180 - third
    return 2 * x + 4
