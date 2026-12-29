"""ข้อ 10 — There are 11 deposits, 2564 to 2574; the last has earned interest once: 500(1.02) + … + 500(1.02)¹¹.

``check`` runs the account year by year."""

PARAMS = {'pay': 500, 'rate': 2, 'start': 2564, 'end': 2574}
ANSWER = sum(500 * 1.02 ** k for k in range(1, 12))
VARIANTS = [{'pay': 800}, {'rate': 3}, {'end': 2583}]


def solve(pay=500, rate=2, start=2564, end=2574):
    q, n = 1 + rate / 100, end - start + 1
    return pay * q * (q ** n - 1) / (q - 1)


def check(pay=500, rate=2, start=2564, end=2574):
    money = 0.0
    for _ in range(start, end + 1):
        money += pay
        money += money * rate / 100
    return money
