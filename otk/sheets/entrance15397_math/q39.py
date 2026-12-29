"""ข้อ 39 — Deposits 100, 200, …, 1200 make 7,800; interest 0.2·Σk(13 − k) = 72.80.

``check`` goes month by month."""
PARAMS = {'rate': 0.2}                          # per cent a month
ANSWER = 7872.8
VARIANTS = [{'rate': 0.5}]


def solve(rate=0.2):
    return 7800 + rate * (13 * 78 - 650)


def check(rate=0.2):
    held = interest = 0
    for k in range(1, 13):
        held += 100 * k
        interest += held * rate / 100
    return held + interest
