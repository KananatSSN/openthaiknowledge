"""ข้อ 23 — Steve reaches 1/8; Davis halves the area once in four steps.

``check`` folds a real square corner by corner and measures; k is Steve's step."""
PARAMS = {'k': 3}
ANSWER = 12
VARIANTS = [{'k': 2}]


def solve(k=3):
    return 4 * k


def check(k=3):
    aim = 1 / 2 ** k
    corners, steps, area = [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)], 0, 1.0
    while area > aim + 1e-9:
        size = abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(corners, corners[1:] + corners[:1]))) / 2 / 4
        middle = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(corners, corners[1:] + corners[:1])]
        for _ in range(4):
            area -= size / 8                  # the corner that is laid on the centre
            steps += 1
        corners = middle
    return steps if abs(area - aim) < 1e-9 else None

