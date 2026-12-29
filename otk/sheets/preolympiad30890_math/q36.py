"""ข้อ 36 — The sides add to 15 and multiply to 36: 12 and 3, so the longest is 12 m.

``check`` tries whole sides."""
import math

PARAMS = {'perimeter': 30, 'area': 36}
ANSWER = 12
VARIANTS = [{'area': 50}, {'perimeter': 26, 'area': 40}, {'perimeter': 34, 'area': 60}]


def solve(perimeter=30, area=36):
    s = perimeter / 2
    return (s + math.sqrt(s * s - 4 * area)) / 2


def check(perimeter=30, area=36):
    return max(a for a in range(1, perimeter // 2) if a * (perimeter // 2 - a) == area)
