"""ข้อ 2 — A cube weighs 3 pyramids, so the ball weighs 6 − 1.

``check`` tries the weights; p is the number of pyramids on scale A."""
PARAMS = {'p': 3}
ANSWER = 5
VARIANTS = [{'p': 4}]


def solve(p=3):
    return 2 * p - 1


def check(p=3):
    return next(b for b in range(1, 50) for c in range(1, 50) if b + p == b + c and b + 1 == c + c)

