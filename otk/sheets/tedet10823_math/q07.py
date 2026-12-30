"""ข้อ 7 — The slope is positive and the line meets the y axis below 0.

``check`` looks for points of the line in each quadrant; s is the sign before c."""
PARAMS = {'s': -1}
ANSWER = 2
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return 2 if s < 0 else 4


def check(s=-1):
    found = set()
    for a, b, c in ((1, 1, 1), (2, 3, 5), (7, 2, 1)):
        for x in range(-60, 61):
            y = (a * x + s * c) / b
            if x and y:
                found.add((1 if y > 0 else 4) if x > 0 else (2 if y > 0 else 3))
    miss = {1, 2, 3, 4} - found
    return miss.pop() if len(miss) == 1 else None

