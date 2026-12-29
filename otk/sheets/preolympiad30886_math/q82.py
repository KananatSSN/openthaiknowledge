"""ข้อ 82 — ⅓·π·9·21 = 63π cm³.

``check`` compares with thin discs."""
import math

PARAMS = {'h': 21, 'r': 3}
ANSWER = 63 * math.pi
VARIANTS = [{'h': 10}, {'r': 5}, {'h': 6, 'r': 4}]
TOL = 1e-3


def solve(h=21, r=3):
    return math.pi * r * r * h / 3


def check(h=21, r=3):
    n = 20_000
    return sum(math.pi * (r * (i + 0.5) / n) ** 2 for i in range(n)) * h / n
