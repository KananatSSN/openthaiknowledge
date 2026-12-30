"""ข้อ 9 — 19, 11 and 9 m².

``check`` counts square metres on a plan; h is the height of the first bedroom."""
PARAMS = {'h': 5}
ANSWER = 39
VARIANTS = [{'h': 6}]


def solve(h=5):
    return (4 * h - 1) + (2 * 1 + (6 - 3) * 3) + 3 * 3


def check(h=5):
    one = {(x, y) for x in range(4) for y in range(h)} - {(0, h - 1)}
    left = {(x, y) for x in range(6) for y in range(3)}
    top = {(x, 3) for x in range(2)}
    return len(one) + len(left | top)

