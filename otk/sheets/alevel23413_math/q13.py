"""ข้อ 13 — 50,000 baht repaid in 24 month-end payments at 1/400 a month: 50,000(1/400)/(1 − (1 + 1/400)⁻²⁴).

``check`` halves an interval for the payment."""

PARAMS = {'loan': 50000, 'rate': 3, 'months': 24}
ANSWER = 50000 / 400 / (1 - (1 + 1 / 400) ** -24)
VARIANTS = [{'loan': 30000}, {'rate': 6}, {'months': 36}]


def solve(loan=50000, rate=3, months=24):
    i = rate / 1200
    return loan * i / (1 - (1 + i) ** -months)


def check(loan=50000, rate=3, months=24):
    lo, hi = 0.0, 2.0 * loan
    for _ in range(100):
        pay = (lo + hi) / 2
        owed = float(loan)
        for _ in range(months):
            owed += owed * rate / 1200 - pay
        lo, hi = (pay, hi) if owed > 0 else (lo, pay)
    return lo
