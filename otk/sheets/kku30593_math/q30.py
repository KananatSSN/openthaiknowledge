"""ข้อ 30 — a 15-gon's angles add to 13 × 180° = 2340°.

The answer is the sum. ``check`` fans triangles from one vertex."""

PARAMS = {'n': 15}
ANSWER = 2340
VARIANTS = [{'n': 5}, {'n': 12}, {'n': 20}]


def solve(n=15):
    return (n - 2) * 180


def check(n=15):
    return sum(180 for _ in range(1, n - 1))
