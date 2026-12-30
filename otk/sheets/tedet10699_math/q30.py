"""ข้อ 30 — 11 boxes of 91.

``check`` gives the boxes out; p is the 1,001 pencils."""
PARAMS = {'p': 1001}
ANSWER = 91
VARIANTS = [{'p': 1100}]


def solve(p=1001):
    return next(p // m for m in range(9, 12) if p % m == 0)


def check(p=1001):
    for m in range(1, p + 1):
        if p % m:
            continue
        got, left = [0] * 4, m
        for places in (4, 3, 2):
            for k in range(places):
                got[k] += 1
                left -= 1
        if left < 0:
            continue
        got[0] += left
        if 2 * got[0] < m:
            return p // m
    return None
