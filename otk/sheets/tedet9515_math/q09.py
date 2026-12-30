"""ข้อ 9 — y = (x − 2)² − 1: 3 + 8.

``check`` finds the parabola from its points; x is the last place."""
PARAMS = {'x': 5}
ANSWER = 11
VARIANTS = [{'x': 6}]


def solve(x=5):
    return 3 + (x - 2) ** 2 - 1


def check(x=5):
    a, b = next((a, b) for a in range(-9, 10) for b in range(-20, 21) if a + b + 3 == 0 and 4 * a + 2 * b + 3 == -1)
    return 16 * a + 4 * b + 3 + a * x * x + b * x + 3

