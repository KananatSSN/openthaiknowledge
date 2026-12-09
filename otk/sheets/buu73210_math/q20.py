"""ข้อ 20 — ดาวน์ 200,000 บาท ผ่อนเดือนละ 15,000 บาท 20 ปี 6% ต่อปี ทบต้นรายเดือน: cash price = 200,000 + 15,000(1 − 1.005^{−240})/0.005
= 2,293,711.58 บาท.

The answer is that price, rounded to satang. ``check`` finds the loan that the payments clear exactly by bisection on the month-by-month balance."""

from ._money import bisect, loan_balance

PARAMS = {"down": 200000.0, "pay": 15000.0, "r": 0.06, "years": 20}
ANSWER = 2293711.58
VARIANTS = [{"years": 10}, {"r": 0.03}, {"down": 0.0, "pay": 8000.0}]
TOL = 1e-9


def solve(down=200000.0, pay=15000.0, r=0.06, years=20):
    i, n = r / 12, 12 * years
    return round(down + pay * (1 - (1 + i) ** -n) / i, 2)


def check(down=200000.0, pay=15000.0, r=0.06, years=20):
    loan = bisect(lambda p: loan_balance(p, pay, r / 12, 12 * years), 0.0, pay * 12 * years)
    return round(down + loan, 2)
