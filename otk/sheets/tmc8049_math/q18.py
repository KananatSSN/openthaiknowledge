"""ข้อ 18 — The points (1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2): six.

``check`` tests a net of points; k is the 8 of the second and third circles."""
PARAMS = {'k': 8}
ANSWER = 6
VARIANTS = [{'k': 6}]


def solve(k=8):
    count = 0
    for s in range(1, 16):                                 # s = x² + y²
        for x in range(1, 4):
            y2 = s - x * x
            y = round(max(y2, 0) ** 0.5)
            count += y > 0 and y * y == y2 and k * min(x, y) > s
    return count


def check(k=8):
    return sum(x * x + y * y < 16 and x * x + y * y < k * x and x * x + y * y < k * y for x in range(-9, 10) for y in range(-9, 10))
