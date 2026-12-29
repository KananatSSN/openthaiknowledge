"""ข้อ 8 — 48 deposits at 0.1% a month: 2,500(1.001 + … + 1.001⁴⁸) = 2,502,500(1.001⁴⁸ − 1).

``check`` runs the account month by month."""

PARAMS = {'pay': 2500, 'rate': 1.2, 'years': 4}
ANSWER = 2502500 * (1.001 ** 48 - 1)
VARIANTS = [{'pay': 1000}, {'rate': 2.4}, {'years': 2}]


def solve(pay=2500, rate=1.2, years=4):
    q = 1 + rate / 1200
    return pay * q * (q ** (12 * years) - 1) / (q - 1)


def check(pay=2500, rate=1.2, years=4):
    money = 0.0
    for _ in range(12 * years):
        money += pay
        money += money * rate / 1200
    return money
