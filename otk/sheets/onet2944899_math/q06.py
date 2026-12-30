"""ข้อ 6 — The slope has the legs 13 − 5 = 8 and 11 − 5 = 6, so it is 10 long: 5 · 20 + 10 · 20 = 300.

``check`` takes the lengths from the corners; deep is the 20."""
from math import sqrt

PARAMS = {'deep': 20}
ANSWER = 300
VARIANTS = [{'deep': 15}]


def solve(deep=20):
    return (5 + sqrt(8 ** 2 + 6 ** 2)) * deep


def check(deep=20):
    pts = [(5, 11), (5, 6), (13, 0)]
    return sum(abs(complex(*b) - complex(*a)) for a, b in zip(pts, pts[1:])) * deep

