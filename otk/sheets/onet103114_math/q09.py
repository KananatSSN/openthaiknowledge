"""ข้อ 9 — tan A = 0.6/0.8 = 3/4, so the tree is 32 · 3/4 = 24 feet high.

``check`` uses the angle itself."""
import math

PARAMS = {'far': 32, 'sin': 0.6, 'cos': 0.8}
ANSWER = 24
VARIANTS = [{'far': 40}, {'sin': 0.8, 'cos': 0.6}, {'far': 26, 'sin': 5 / 13, 'cos': 12 / 13}]


def solve(far=32, sin=0.6, cos=0.8):
    return far * sin / cos


def check(far=32, sin=0.6, cos=0.8):
    line = far / cos                             # the line of sight
    return math.sqrt(line ** 2 - far ** 2)
