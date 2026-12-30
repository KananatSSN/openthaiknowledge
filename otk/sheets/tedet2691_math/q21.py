"""ข้อ 21 — 60 cm by 45 cm.

``check`` takes the outer edges of the circles; c is the number of circles in a row."""
PARAMS = {'c': 3}
ANSWER = 210
VARIANTS = [{'c': 5}]


def solve(c=3):
    wide = 30 + 15 * (c - 1)
    high = 30 + 15
    return 2 * (wide + high)


def check(c=3):
    centres = [(15 * i, 15 * j) for i in range(c) for j in range(2)]
    xs = [x + s for x, _ in centres for s in (-15, 15)]
    ys = [y + s for _, y in centres for s in (-15, 15)]
    return 2 * (max(xs) - min(xs)) + 2 * (max(ys) - min(ys))

