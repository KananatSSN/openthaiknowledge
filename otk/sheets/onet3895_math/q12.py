"""ข้อ 12 — 81 + 30 + 155 = 266, so 34 back.

``check`` pays piece by piece in satang; n is the number of pens."""
PARAMS = {'n': 6}
ANSWER = 34
VARIANTS = [{'n': 4}]


def solve(n=6):
    return 300 - 13.5 * n - 30 - 155


def check(n=6):
    s = 30000
    for price, k in ((1350, n), (250, 12), (3875, 4)):
        for _ in range(k):
            s -= price
    return s / 100

