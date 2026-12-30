"""ข้อ 5 — 100 − 7 · 7 = 51.

``check`` takes the balls out; n is the number of times."""
PARAMS = {'n': 7}
ANSWER = 51
VARIANTS = [{'n': 6}]


def solve(n=7):
    return 100 - 7 * n


def check(n=7):
    box = list(range(100))
    for _ in range(n):
        box = box[7:]
    return len(box)

