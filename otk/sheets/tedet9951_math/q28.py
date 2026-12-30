"""ข้อ 28 — 40 forward and 8 back.

``check`` tries the number of heads; d is the distance."""
PARAMS = {'d': 32}
ANSWER = 8
VARIANTS = [{'d': 40}]


def solve(d=32):
    return next(h for h in range(13) if abs(5 * h - 2 * (12 - h)) >= d)


def check(d=32):
    places = {(0, 0)}
    for _ in range(12):
        places = {(x + 5, h + 1) for x, h in places} | {(x - 2, h) for x, h in places}
    return min(h for x, h in places if max(x, -x) >= d)

