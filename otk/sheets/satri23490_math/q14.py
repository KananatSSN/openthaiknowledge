"""ข้อ 14 — a 4 × 4 grid holds 16 unit squares, 9 of side 2, 4 of side 3 and 1 of side 4: 16 + 36 + 36 + 16 = 104.

The answer is the total area of all squares. ``check`` lists every square."""

PARAMS = {'n': 4}
ANSWER = 104
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 6}]


def solve(n=4):
    return sum((n - k + 1) ** 2 * k * k for k in range(1, n + 1))


def check(n=4):
    return sum(k * k for k in range(1, n + 1) for x in range(n) for y in range(n) if x + k <= n and y + k <= n)
