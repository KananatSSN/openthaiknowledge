"""ข้อ 20 — The ellipse is centred at (1, 2) and reaches down to (1, −1), the lower vertex of the hyperbola around (1, 3): one point.

``check`` puts the hyperbola into the ellipse and counts the points; k is the 79."""
from math import sqrt

PARAMS = {'k': 79}
ANSWER = 1
VARIANTS = [{'k': 0}]


def solve(k=79):
    # 9(x − 1)² = 144 − 16(y − 2)² and 16(x − 1)² = 9(y − 3)² − 65 − k: 337v² − 1186v − 2304 + … = 0 in y
    # 16·(144 − 16(y − 2)²) = 9·(9(y − 3)² − 65 − k)
    a, b, c = 81 + 256, -486 - 1024, 729 - 585 - 9 * k - 2304 + 1024
    d = b * b - 4 * a * c
    count = 0
    for y in {(-b - sqrt(d)) / (2 * a), (-b + sqrt(d)) / (2 * a)}:
        v = round(144 - 16 * (y - 2) ** 2, 9)
        count += 1 if v == 0 else 2 if v > 0 else 0
    return count


def check(k=79):
    # walk along the right half of the ellipse; a zero at an end is on the axis x = 1 and counts once
    def g(y):
        x = 1 + sqrt(max(0.0, 144 - 16 * (y - 2) ** 2)) / 3
        return 16 * x * x - 9 * y * y - 32 * x + 54 * y + k
    n = 6000
    v = [g(-1 + 6 * j / n) for j in range(n + 1)]
    return (abs(v[0]) < 1e-9) + (abs(v[-1]) < 1e-9) + 2 * sum(a * b < 0 for a, b in zip(v[1:-1], v[2:-1]))
