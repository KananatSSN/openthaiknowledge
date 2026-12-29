"""ข้อ 14 — Legs x and 0.75x with x · 0.75x/2 = 600 give 40 and 30; the hypotenuse is 50 and the perimeter 120.

``check`` tries whole legs."""
import math

PARAMS = {'area': 600, 'percent': 75}
ANSWER = 120
VARIANTS = [{'area': 54}, {'area': 120, 'percent': 41 + 2 / 3}]


def solve(area=600, percent=75):
    x = math.sqrt(2 * area / (percent / 100))
    return x + x * percent / 100 + math.hypot(x, x * percent / 100)


def check(area=600, percent=75):
    x = next(x for x in range(1, 2 * area) if abs(x * x * percent / 200 - area) < 1e-6)
    y = 2 * area // x
    return x + y + next(z for z in range(x, x + y) if z * z == x * x + y * y)
