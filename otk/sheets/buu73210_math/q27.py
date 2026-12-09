"""ข้อ 27 — เงินได้สุทธิ 320,000 บาท: 0% to 150,000, 5% on 150,000 (7,500), 10% on the last 20,000 (2,000): 9,500 บาท.

The answer is 9,500. ``check`` taxes the income baht by baht (in 100-baht steps) at its bracket's rate."""


PARAMS = {"income": 320000.0}
ANSWER = 9500.0
VARIANTS = [{"income": 100000.0}, {"income": 800000.0}, {"income": 2500000.0}]
TOL = 1e-9

BRACKETS = ((150000, 0.0), (300000, 0.05), (500000, 0.10), (750000, 0.15), (1000000, 0.20), (2000000, 0.25), (4000000, 0.30), (float("inf"), 0.35))


def solve(income=320000.0):
    tax, lower = 0.0, 0.0
    for upper, rate in BRACKETS:
        tax += max(0.0, min(income, upper) - lower) * rate
        lower = upper
    return tax


def check(income=320000.0):
    tax, step = 0.0, 100
    for k in range(int(income // step)):
        mid = k * step + step / 2
        rate = next(r for upper, r in BRACKETS if mid <= upper)
        tax += step * rate
    return tax
