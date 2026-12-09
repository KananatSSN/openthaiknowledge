"""ข้อ 16 — with u = 9^x and v = 3^y the condition is 2uv − u² − v² = −(u − v)² ≥ 0, so u = v and y = 2x: five pairs in A × A.

The answer is |B|. ``solve`` counts y = 2x; ``check`` tests all pairs with exact integers."""

PARAMS = {'n': 10}
ANSWER = 5
VARIANTS = [{'n': 4}, {'n': 21}, {'n': 7}]


def solve(n=10):
    return sum(1 for x in range(1, n + 1) if 2 * x <= n)


def check(n=10):
    return sum(1 for x in range(1, n + 1) for y in range(1, n + 1) if 2 * 3 ** (2 * x + y) - 9 ** y - 81 ** x >= 0)
