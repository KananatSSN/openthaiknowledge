"""ข้อ 40 — A rode x km south and B x − 20 km east; x² + (x − 20)² = 100² gives x = 80 (option 3).

The answer is A's distance for gap g and separation D. ``check`` tries x."""

PARAMS = {'g': 20, 'D': 100}
ANSWER = 80
VARIANTS = [{'g': 14, 'D': 26}, {'g': 7, 'D': 13}, {'g': 10, 'D': 50}]


def solve(g=20, D=100):
    import math
    v = (2 * g + math.sqrt(4 * g * g - 8 * (g * g - D * D))) / 4
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(g=20, D=100):
    for x in range(1, 100000):
        if x * x + (x - g) ** 2 == D * D:
            return x
    return None
