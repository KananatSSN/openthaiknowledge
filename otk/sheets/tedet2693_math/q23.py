"""ข้อ 23 — Mango 11, orange and watermelon 6, durian 8, rose apple 4.

``check`` tries the numbers; n is the number of pupils."""
PARAMS = {'n': 35}
ANSWER = 16
VARIANTS = [{'n': 44}]


def solve(n=35):
    mango = (2 * n + 29) // 9
    return 2 * (mango - 5 + 2)


def check(n=35):
    for apple in range(1, n):
        durian = 2 * apple
        orange = durian - 2
        mango = orange + 5
        if durian + mango + 2 * orange + apple == n and mango > durian:
            return 2 * durian

