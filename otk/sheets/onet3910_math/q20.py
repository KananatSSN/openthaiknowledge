"""ข้อ 20 — The top is 9 by 7 in the drawing: 32 cm, in reality 320.

``check`` walks around the outline with coordinates; w is the width of the boards."""
PARAMS = {'w': 2}
ANSWER = 320
VARIANTS = [{'w': 1}]


def solve(w=2):
    return 10 * 2 * (5 + 2 * w + 3 + 2 * w)


def check(w=2):
    p = [(0, 0), (2 * w + 5, 0), (2 * w + 5, 2 * w + 3), (0, 2 * w + 3)]
    return 10 * sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(p, p[1:] + p[:1]))
