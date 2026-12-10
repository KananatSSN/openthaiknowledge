"""ข้อ 9 — losing 5% a year, 100,000 baht is worth 90,250 after 2 years: 9,750 less.

The answer is the loss. ``check`` steps year by year in satang."""

PARAMS = {'amount': 100000, 'pct': 5, 'years': 2}
ANSWER = 9750.0
VARIANTS = [{'years': 3}, {'pct': 10}, {'amount': 50000}]
TOL = 1e-9


def solve(amount=100000, pct=5, years=2):
    return amount * (1 - (1 - pct / 100) ** years)


def check(amount=100000, pct=5, years=2):
    v = amount * 100
    for _ in range(years):
        v = v * (100 - pct) / 100
    return amount - v / 100
