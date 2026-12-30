"""ข้อ 5 — 160 and a quarter of it.

``check`` takes 25 satang from every baht; p is the price."""
PARAMS = {'p': 160}
ANSWER = 200
VARIANTS = [{'p': 180}]


def solve(p=160):
    return p * 125 // 100


def check(p=160):
    return p + sum(25 for _ in range(p)) // 100

