"""ข้อ 53 — (2x + 3)(3x − 8) = 6x² − 7x − 24, so 12 − 7 + 24 + 1 = 30.

(px + q)(rx + s) = ax² + bx + c, then 2a + b − c + 1. ``check`` uses values at −1, 0 and 1."""

PARAMS = {'p': 2, 'q': 3, 'r': 3, 's': -8}
ANSWER = 30
VARIANTS = [{'s': 1}, {'p': 4, 'q': -1}, {'q': 5, 'r': -2, 's': 6}]


def solve(p=2, q=3, r=3, s=-8):
    return 2 * p * r + (p * s + q * r) - q * s + 1


def check(p=2, q=3, r=3, s=-8):
    lo, mid, hi = ((p * x + q) * (r * x + s) for x in (-1, 0, 1))
    a, b = (hi + lo) // 2 - mid, (hi - lo) // 2
    return 2 * a + b - mid + 1
