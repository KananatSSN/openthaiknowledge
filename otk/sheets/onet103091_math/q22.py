"""ข้อ 22 — 3 duck eggs cost as much as 4 hen eggs, so 6 cost as much as 8: 4 + 8 = 12.

``check`` tries prices; hens is the 8."""
PARAMS = {'hens': 8}
ANSWER = 12
VARIANTS = [{'hens': 10}]


def solve(hens=8):
    return 4 + 6 * (hens - 4) // 3


def check(hens=8):
    for c in range(1, 100):
        for d in range(1, 300):
            money = 4 * c + 6 * d
            if money == hens * c + 3 * d and money % c == 0:
                return money // c

