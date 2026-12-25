"""ข้อ 30 — the first term is −log₂(4x + 24), so 8 − 4x − x² = 4x + 24, (x + 4)² = 0 and x = −4: (a + 1)² = 9.

The constants 24 and 8 are d and c. ``check`` tests whole numbers in the printed equation."""
import math

PARAMS = {'d': 24, 'c': 8}
ANSWER = 9
VARIANTS = [{'d': 23}, {'d': 20}, {'d': 15}]


def solve(d, c):
    a = -4 + math.isqrt(16 - (d - c))                    # x² + 8x + (d − c) = 0, larger root
    return (a + 1) ** 2 if 4 * a + d > 0 else None


def check(d, c):
    good = [x for x in range(-50, 50) if 4 * x + d > 0 and c - 4 * x - x * x > 0
            and abs(2 * math.log(4 * x + d, 0.25) + math.log2(c - 4 * x - x * x)) < 1e-9]
    return (max(good) + 1) ** 2
