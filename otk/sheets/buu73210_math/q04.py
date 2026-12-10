"""ข้อ 4 — ราคาบ้านปี 2555 = 1,500,000 บาท → ปี 2557: price × CPI₂₅₅₇/CPI₂₅₅₅ = 1,500,000 × 103.86/101.18 = 1,539,731.17 บาท.

The answer is that price, rounded to satang. ``check`` prices the house in 'basket units' of year 2554 (CPI 100) and back."""


PARAMS = {"price": 1500000.0, "y0": 2555, "y1": 2557}
ANSWER = 1539731.17
VARIANTS = [{"y1": 2560}, {"y0": 2552}, {"price": 800000.0, "y0": 2556, "y1": 2559}]
TOL = 1e-9

CPI = {2552: 96.60, 2553: 97.19, 2554: 100.0, 2555: 101.18, 2556: 102.79, 2557: 103.86, 2558: 104.59, 2559: 106.75, 2560: 107.71}


def solve(price=1500000.0, y0=2555, y1=2557):
    return round(price * CPI[y1] / CPI[y0], 2)


def check(price=1500000.0, y0=2555, y1=2557):
    base_units = price / (CPI[y0] / 100)
    return round(base_units * CPI[y1] / 100, 2)
