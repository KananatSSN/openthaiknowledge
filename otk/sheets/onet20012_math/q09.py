"""ข้อ 9 — 3 years are 6 periods at 3%, so the loan is 11,940.52(1.03)⁻⁶ ≈ 10,000 baht.

``check`` halves an interval for the loan."""

PARAMS = {'owed': 11940.52, 'rate': 6, 'years': 3}
ANSWER = 11940.52 * 1.03 ** -6
VARIANTS = [{'owed': 20000}, {'rate': 4}, {'years': 5}]


def solve(owed=11940.52, rate=6, years=3):
    return owed * (1 + rate / 200) ** (-2 * years)


def check(owed=11940.52, rate=6, years=3):
    lo, hi = 0.0, owed
    for _ in range(200):
        debt = loan = (lo + hi) / 2
        for _ in range(2 * years):
            debt += debt * rate / 200
        lo, hi = (loan, hi) if debt < owed else (lo, loan)
    return lo
