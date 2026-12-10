"""ข้อ 6 — the rings need 1.5 + 3 = 4.5 baht of gold (247500) and 900 + 1500 making fees; the chain is worth 233750: she pays 16150 more
(option 3).

The answer is the amount to add (negative for a refund). Gold weights are in hundredths of a baht. ``check`` prices each ring."""

from fractions import Fraction

PARAMS = {'chain': 425, 'r1': (3, 50, 600), 'r2': (4, 75, 500), 'price': 55000}
ANSWER = 16150
VARIANTS = [{'chain': 500}, {'price': 50000}, {'r1': (2, 50, 600)}]


def solve(chain=425, r1=(3, 50, 600), r2=(4, 75, 500), price=55000):
    gold = r1[0] * r1[1] + r2[0] * r2[1]
    fee = Fraction(r1[0] * r1[1] * r1[2] + r2[0] * r2[1] * r2[2], 100)
    v = Fraction((gold - chain) * price, 100) + fee
    return int(v) if v.denominator == 1 else float(v)


def check(chain=425, r1=(3, 50, 600), r2=(4, 75, 500), price=55000):
    cost = 0.0
    for n, w, fee in (r1, r2):
        for _ in range(n):
            cost += w / 100 * (price + fee)
    v = cost - chain / 100 * price
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
