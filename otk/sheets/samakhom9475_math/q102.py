"""ข้อ 102 — x + 1.5y ≤ 8 and 2x + y ≤ 8 meet at (2, 4): 600 · 2 + 700 · 4 = 4000 baht.

``check`` lists the whole-number plans; a is the profit on an A."""
PARAMS = {'a': 600}
ANSWER = 4000
VARIANTS = [{'a': 1500}]


def solve(a=600):
    # greatest y for x = 1, 2, 3
    return max(a * x + 700 * int(min((8 - x) / 1.5, 8 - 2 * x)) for x in (1, 2, 3))


def check(a=600):
    return max(a * x + 700 * y for x in range(1, 9) for y in range(1, 9) if 2 * x + 3 * y <= 16 and 2 * x + y <= 8)
