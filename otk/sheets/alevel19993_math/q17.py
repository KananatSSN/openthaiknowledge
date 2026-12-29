"""ข้อ 17 — Seven payments, the first at once: R(1 + v + … + v⁶) = 30,000 with v = 1/1.005.

So R = 30,000(1 − v)/(1 − v⁷). ``check`` halves an interval for R."""

PARAMS = {'price': 30000, 'rate': 6, 'payments': 7}
ANSWER = 30000 * (1 - 1.005 ** -1) / (1 - 1.005 ** -7)
VARIANTS = [{'price': 18000}, {'rate': 12}, {'payments': 13}]


def solve(price=30000, rate=6, payments=7):
    v = 1 / (1 + rate / 1200)
    return price * (1 - v) / (1 - v ** payments)


def check(price=30000, rate=6, payments=7):
    lo, hi = 0.0, float(price)
    for _ in range(100):
        pay = (lo + hi) / 2
        owed = price - pay
        for _ in range(payments - 1):
            owed = owed * (1 + rate / 1200) - pay
        lo, hi = (pay, hi) if owed > 0 else (lo, pay)
    return lo
