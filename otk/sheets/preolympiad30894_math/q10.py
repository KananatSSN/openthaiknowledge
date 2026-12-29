"""ข้อ 10 — 5419² − 4581² = 838·10,000 = 2·4190·1000, so the root is 4190 + 1000 = 5190.

The numbers are 5000 ± h, 10h and 1000 with h = 419. ``check`` takes the root of the printed sum."""
import math

PARAMS = {'h': 419}
ANSWER = 5190
VARIANTS = [{'h': 100}, {'h': 237}, {'h': 305}]


def solve(h=419):
    return 10 * h + 1000


def check(h=419):
    total = (5000 + h) ** 2 + (10 * h) ** 2 + 1000 ** 2 - (5000 - h) ** 2
    r = math.isqrt(total)
    assert r * r == total
    return r
