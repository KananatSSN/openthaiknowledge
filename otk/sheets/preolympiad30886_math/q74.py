"""ข้อ 74 — The sides add to 14; closest but unequal are 6 and 8, with diagonal 10.

``check`` lists every rectangle."""
import math

PARAMS = {'perimeter': 28}
ANSWER = 10
VARIANTS = [{'perimeter': 34}, {'perimeter': 20}, {'perimeter': 46}]


def solve(perimeter=28):
    half = perimeter // 2
    w = (half - 1) // 2
    return math.hypot(w, half - w)


def check(perimeter=28):
    half = perimeter // 2
    return min(math.hypot(w, half - w) for w in range(1, half) if w != half - w)
