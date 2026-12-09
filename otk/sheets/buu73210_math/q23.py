"""ข้อ 23 — ดาวน์ 350,000 บาท ผ่อนเดือนละ 9,000 บาท 36 เดือน 6% ต่อปี ทบต้นรายเดือน: value = 350,000 + 9,000(1 − 1.005^{−36})/0.005
= 645,839.15 บาท (the cash price, as the transcriber reads it).

The answer is that value, rounded to satang. ``check`` finds the loan the payments clear by bisection."""

from ._money import bisect, loan_balance

PARAMS = {"down": 350000.0, "pay": 9000.0, "r": 0.06, "months": 36}
ANSWER = 645839.15
VARIANTS = [{"months": 48}, {"r": 0.03}, {"down": 100000.0, "pay": 5000.0}]
TOL = 1e-9


def solve(down=350000.0, pay=9000.0, r=0.06, months=36):
    i = r / 12
    return round(down + pay * (1 - (1 + i) ** -months) / i, 2)


def check(down=350000.0, pay=9000.0, r=0.06, months=36):
    loan = bisect(lambda p: loan_balance(p, pay, r / 12, months), 0.0, pay * months)
    return round(down + loan, 2)
