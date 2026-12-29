"""ข้อ 10 — The price is the present value of 24 payments at 0.5% a month: 4,000(1 − v²⁴)/(1.005(1 − v)), v = 1/1.005.

``check`` works back from the last payment."""

PARAMS = {'pay': 4000, 'rate': 6, 'months': 24}
ANSWER = 4000 * (1 - 1.005 ** -24) / (1.005 * (1 - 1.005 ** -1))
VARIANTS = [{'pay': 2500}, {'rate': 12}, {'months': 36}]


def solve(pay=4000, rate=6, months=24):
    q = 1 + rate / 1200
    return pay * (1 - q ** -months) / (q * (1 - 1 / q))


def check(pay=4000, rate=6, months=24):
    owed = 0.0                                   # nothing is left after the last payment
    for _ in range(months):
        owed = (owed + pay) / (1 + rate / 1200)
    return owed
