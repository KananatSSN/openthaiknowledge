"""ข้อ 8 — x²/2 + (12 − x)² is smallest for x = 8.

``check`` scans the millimetres; s is the 12."""
PARAMS = {'s': 12}
ANSWER = 8
VARIANTS = [{'s': 9}]


def solve(s=12):
    return 2 * s / 3


def check(s=12):
    return min(range(10 * s + 1), key=lambda x: x * x + 2 * (10 * s - x) ** 2) / 10

