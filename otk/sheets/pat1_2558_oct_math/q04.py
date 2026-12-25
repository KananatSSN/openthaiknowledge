"""ข้อ 4 — 3 − 4 sin² t = sin 3t/sin t, so the product is sin 729°/sin 9° = sin 9°/sin 9° = 1.

There are n factors, starting from t degrees, each angle three times the one before. ``check`` multiplies them."""
import math

PARAMS = {'t': 9, 'n': 4}
ANSWER = 1
VARIANTS = [{'t': 10}, {'n': 2}, {'t': 7, 'n': 3}]


def solve(t, n):
    return math.sin(math.radians(3 ** n * t % 360)) / math.sin(math.radians(t))


def check(t, n):
    value = 1.0
    for k in range(n):
        value *= 3 - 4 * math.sin(math.radians(3 ** k * t % 360)) ** 2
    return value
