"""ข้อ 15 — 126° are 21 minutes: 1.41.

``check`` turns the hand minute by minute; a is the 126°."""
PARAMS = {'a': 126}
ANSWER = 42
VARIANTS = [{'a': 90}]


def solve(a=126):
    return 1 + 20 + a // 6


def check(a=126):
    h, m, turned = 1, 20, 0
    while turned < a:
        turned += 6
        m += 1
        if m == 60:
            h, m = h + 1, 0
    return h + m

