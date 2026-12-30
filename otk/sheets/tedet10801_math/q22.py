"""ข้อ 22 — 20 pieces from 2 logs: 18 cuts.

``check`` cuts one by one; f is the number of frames."""
PARAMS = {'f': 5}
ANSWER = 72
VARIANTS = [{'f': 6}]


def solve(f=5):
    return 4 * (4 * f - 2)


def check(f=5):
    pieces, minutes = 2, 0
    while pieces < 4 * f:
        pieces += 1
        minutes += 4
    return minutes

