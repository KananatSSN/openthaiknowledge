"""ข้อ 22 — ฝากทุก 6 เดือน ครั้งละ 50,000 บาท จากอายุ 3 ถึง 22 ปี (38 งวด), read as 2.5% per year compounded half-yearly (1.25% per
period): 50,000((1.0125)³⁸ − 1)/0.0125.

The answer is that sum, rounded to satang. ``check`` simulates the account period by period (``_money.deposits``)."""

from ._money import deposits

PARAMS = {"pay": 50000.0, "r": 0.025, "age0": 3, "age1": 22}
ANSWER = round(50000 * (1.0125 ** 38 - 1) / 0.0125, 2)
VARIANTS = [{"age1": 18}, {"r": 0.05}, {"pay": 10000.0, "age0": 0}]
TOL = 1e-9
NOTE = "The transcriber left this blank: '2.5%' carries no 'per year'. Recorded as the usual annual rate, 1.25% per half-year; read per half-year it would be 3,111,364.83."


def solve(pay=50000.0, r=0.025, age0=3, age1=22):
    i, n = r / 2, 2 * (age1 - age0)
    return round(pay * ((1 + i) ** n - 1) / i, 2)


def check(pay=50000.0, r=0.025, age0=3, age1=22):
    return round(deposits(pay, r / 2, 2 * (age1 - age0)), 2)
