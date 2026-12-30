"""ข้อ 20 — 283 with its first two digits exchanged.

``check`` tries all numbers; p is the product."""
PARAMS = {'p': 2547}
ANSWER = 823
VARIANTS = [{'p': 2574}]


def solve(p=2547):
    x = p // 9
    return 100 * (x // 10 % 10) + 10 * (x // 100) + x % 10


def check(p=2547):
    return next(n for n in range(100, 1000) if 9 * int(str(n)[1] + str(n)[0] + str(n)[2]) == p)

