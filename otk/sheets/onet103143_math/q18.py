"""ข้อ 18 — The sides are k, k√3 and 2k with k(3 + √3) = 3 − √3, so k = 2 − √3 and the middle side is 2√3 − 3.

``check`` halves an interval until the perimeter fits."""
import math

PARAMS = {'perimeter': 3 - math.sqrt(3)}
ANSWER = 2 * math.sqrt(3) - 3
VARIANTS = [{'perimeter': 3 + math.sqrt(3)}, {'perimeter': 12}]


def solve(perimeter=3 - math.sqrt(3)):
    return perimeter / (3 + math.sqrt(3)) * math.sqrt(3)


def check(perimeter=3 - math.sqrt(3)):
    low, high = 0.0, perimeter
    for _ in range(200):
        longest = (low + high) / 2
        total = longest * (1 + math.sin(math.radians(60)) + math.cos(math.radians(60)))
        low, high = (longest, high) if total < perimeter else (low, longest)
    return low * math.sin(math.radians(60))
