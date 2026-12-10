"""ข้อ 26 — TARO 8, MOMO 8 + 3 = 11, KOKO 8 + 5 = 13: 32 baht in all (option 4).

The answer is taro + (taro + more) + (taro + less_than_koko). ``check`` adds each son's money one baht at a time."""

PARAMS = {'taro': 8, 'momo_more': 3, 'koko_more': 5}
ANSWER = 32
VARIANTS = [{'taro': 10}, {'momo_more': 6}, {'taro': 4, 'momo_more': 1, 'koko_more': 2}]


def solve(taro=8, momo_more=3, koko_more=5):
    return taro + (taro + momo_more) + (taro + koko_more)


def check(taro=8, momo_more=3, koko_more=5):
    t = 0
    for amount in (taro, taro + momo_more, taro + koko_more):
        for _ in range(amount):
            t += 1
    return t
