"""ข้อ 24 — x < 4 + (4 + 6) + (6 + 7) + 7 = 34.

``check`` turns the roads around the house and takes the longest trip; b is the 7 km to the bookshop."""
from cmath import rect
from math import floor, pi

PARAMS = {'b': 7}
ANSWER = 33
VARIANTS = [{'b': 9}]


def solve(b=7):
    return 4 + (4 + 6) + (6 + b) + b - 1


def check(b=7):
    best = 0.0
    for i in range(1, 2000):                     # the angles at the house are below 180° and add to 360°
        p = q = pi - i * 1e-4
        trip = 4 + abs(4 - 6 * rect(1, p)) + abs(6 - b * rect(1, q)) + b
        best = max(best, trip)
    return floor(best)

