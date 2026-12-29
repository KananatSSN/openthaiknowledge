"""ข้อ 10 — x³ − 6x² + 9x + 1 runs between 1 (x = 0, 3) and 5 (x = 1), so k must be more than 5.

``check`` takes the greatest value on a grid that contains x = 1."""
PARAMS = {'c': 1}
ANSWER = 5
VARIANTS = [{'c': -6}, {'c': 3}]


def solve(c=1):
    return max(abs(c), abs(c + 4))


def check(c=1):
    return max(abs(x ** 3 - 6 * x * x + 9 * x + c) for x in (k / 1000 for k in range(3001)))
