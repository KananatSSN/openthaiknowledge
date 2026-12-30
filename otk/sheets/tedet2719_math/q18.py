"""ข้อ 18 — Four numbers in each five: 48 up to 60, then 61, 62.

``check`` crosses out and counts; n is the place."""
PARAMS = {'n': 50}
ANSWER = 62
VARIANTS = [{'n': 60}]


def solve(n=50):
    return (n - 1) // 4 * 5 + (n - 1) % 4 + 1


def check(n=50):
    return [x for x in range(1, 2 * n) if x % 5][n - 1]

