"""ข้อ 1 — notebook ราคา P = 28,800 บาท บวก VAT 7%: P(1 + 0.07) = 30,816 บาท.

The answer is 30,816. ``check`` adds the tax as a separate amount."""


PARAMS = {"p": 28800.0, "vat": 0.07}
ANSWER = 30816.0
VARIANTS = [{"p": 1000.0}, {"vat": 0.1}, {"p": 59900.0, "vat": 0.05}]
TOL = 1e-6


def solve(p=28800.0, vat=0.07):
    return p * (1 + vat)


def check(p=28800.0, vat=0.07):
    tax = sum(p / 100 * vat for _ in range(100))
    return p + tax
