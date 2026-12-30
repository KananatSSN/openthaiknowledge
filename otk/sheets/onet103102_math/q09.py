"""ข้อ 9 — 3 · 4/2 + 5 · 2/2 = 11.

``check`` uses coordinates with the common side on the axis; h is the 2."""
PARAMS = {'h': 2}
ANSWER = 11
VARIANTS = [{'h': 3}]


def solve(h=2):
    return 6 + 5 * h / 2


def check(h=2):
    # the right angle lies 1.8 along and 2.4 above the side of 5
    p = [(0, 0), (2, -h), (5, 0), (1.8, 2.4)]
    return round(abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2, 9)

