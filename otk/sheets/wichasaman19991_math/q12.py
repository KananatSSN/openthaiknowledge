"""ข้อ 12 — 22,000 baht is owed at 1.25% a month for 24 months, so the instalment is option 4, 22,000(1.0125)(1 − 1.0125⁻¹)/(1 − 1.0125⁻²⁴).

``check`` runs the debt month by month and finds the instalment that clears it."""

PARAMS = {'price': 25_000, 'down': 12, 'rate': 15, 'months': 24}
ANSWER = 22_000 * 1.0125 * (1 - 1.0125 ** -1) / (1 - 1.0125 ** -24)
VARIANTS = [{'down': 20}, {'months': 12}, {'price': 60_000, 'rate': 24, 'months': 36}]


def solve(price=25_000, down=12, rate=15, months=24):
    i = rate / 1200
    return price * (100 - down) / 100 * i / (1 - (1 + i) ** -months)


def check(price=25_000, down=12, rate=15, months=24):
    def left(pay):
        debt = price - price * down / 100
        for _ in range(months):
            debt += debt * rate / 1200 - pay
        return debt

    return left(0.0) / (left(0.0) - left(1.0))   # the final debt is linear in the instalment
