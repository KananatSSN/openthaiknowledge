"""ข้อ 12 — 408000/8500 = 48 months, 23 more.

``check`` pays month by month; n is the 25."""
PARAMS = {'n': 25}
ANSWER = 23
VARIANTS = [{'n': 30}]


def solve(n=25):
    return 48 - n


def check(n=25):
    money = 816000 // 2 - n * 8500
    k = 0
    while money >= 8500:
        money, k = money - 8500, k + 1
    return k

