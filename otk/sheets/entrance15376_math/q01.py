"""ข้อ 1 — A = [−2, 8] and B = (−3, 7), so A − B = [7, 8].

``check`` tests whole and half numbers in both sets."""
from math import sqrt

PARAMS = {'p': 6, 'q': 16, 'c': 2, 'r': 5}
ANSWER = 15
VARIANTS = [{'c': 1}, {'r': 6}]


def solve(p=6, q=16, c=2, r=5):
    top = (p + sqrt(p * p + 4 * q)) / 2
    return c + r + top                  # B already starts below A


def check(p=6, q=16, c=2, r=5):
    xs = [i / 2 for i in range(-100, 101)]
    left = [x for x in xs if x * x - p * x - q <= 0 and not abs(c - x) < r]
    return left[0] + left[-1]
