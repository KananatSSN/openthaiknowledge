"""ข้อ 16 — five cubes of side 7 hold 5 × 343 = 1715 cm³ (option 3).

The answer is the total volume. ``check`` counts unit cubes."""

PARAMS = {'s': 7, 'n': 5}
ANSWER = 1715
VARIANTS = [{'n': 3}, {'s': 4}, {'s': 10, 'n': 2}]


def solve(s=7, n=5):
    return n * s ** 3


def check(s=7, n=5):
    return sum(1 for _ in range(n) for _ in range(s) for _ in range(s) for _ in range(s))
