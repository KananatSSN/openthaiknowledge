"""ข้อ 11 — The loan runs 2 + 1 = 3 years, 6 half-year periods at 6%, so it was 283,704(1.06)⁻⁶ baht.

``check`` finds the loan by growing it period by period."""

PARAMS = {'due': 283_704, 'rate': 12, 'years': 3, 'per_year': 2}
ANSWER = 283_704 * 1.06 ** -6
VARIANTS = [{'years': 2}, {'per_year': 4}, {'due': 50_000, 'rate': 8}]


def solve(due=283_704, rate=12, years=3, per_year=2):
    return due * (1 + rate / 100 / per_year) ** (-years * per_year)


def check(due=283_704, rate=12, years=3, per_year=2):
    def grown(p):
        for _ in range(years * per_year):
            p += p * rate / (100 * per_year)
        return p

    lo, hi = 0.0, float(due)
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if grown(mid) < due else (lo, mid)
    return (lo + hi) / 2
