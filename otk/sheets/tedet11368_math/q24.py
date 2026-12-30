"""ข้อ 24 — 53 points and 88 lines.

``check`` draws the stairs; n is the number of the picture."""
PARAMS = {'n': 8}
ANSWER = 141
VARIANTS = [{'n': 7}]


def solve(n=8):
    points = (n + 1) * (n + 2) // 2 + n
    lines = n * (n + 3)
    return points + lines


def check(n=8):
    points, lines = set(), set()
    for x in range(n):
        for y in range(n - x):
            c = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
            points |= set(c)
            lines |= {frozenset(t) for t in zip(c, c[1:] + c[:1])}
    return len(points) + len(lines)

