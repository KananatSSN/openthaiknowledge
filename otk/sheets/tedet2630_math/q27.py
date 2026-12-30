"""ข้อ 27 — Seven fights and six breaks.

``check`` plays the tournament; n is the 8 athletes."""
PARAMS = {'n': 8}
ANSWER = 53
VARIANTS = [{'n': 16}]


def solve(n=8):
    return (n - 1) * 5 + (n - 2) * 3


def check(n=8):
    left, time = n, 0
    while left > 1:
        if time:
            time += 3
        time += 5
        left -= 1                                # the loser goes home
    return time

