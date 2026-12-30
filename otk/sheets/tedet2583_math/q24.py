"""ข้อ 24 — 2(2t + 9 − t²) is largest for t = 1.

``check`` scans the rectangles; c is the 5."""
PARAMS = {'c': 5}
ANSWER = 20
VARIANTS = [{'c': 12}]


def solve(c=5):
    return 2 * (c + 4 + 1)


def check(c=5):
    best = 0
    for i in range(1, 300):
        x = 2 + i / 100
        y = -x * x + 4 * x + c
        if y > 0:
            best = max(best, 2 * (2 * (x - 2) + y))
    return round(best, 9)

