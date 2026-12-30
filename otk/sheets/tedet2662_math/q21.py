"""ข้อ 21 — 2 · (145 + 96).

``check`` walks round the figure; h is the 41 cm."""
PARAMS = {'h': 41}
ANSWER = 482
VARIANTS = [{'h': 52}]


def solve(h=41):
    return 2 * (145 + 55 + h)


def check(h=41):
    p = [(0, h), (0, h + 55), (145, h + 55), (145, h), (82, h), (82, 0), (25, 0), (25, h)]
    assert p[5][0] - p[6][0] == 57
    return sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(p, p[1:] + p[:1]))

