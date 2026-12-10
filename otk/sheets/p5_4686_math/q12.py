"""ข้อ 12 — bought at 19,500 and sold at 11,700: a loss of 7,800 baht, 7,800/19,500 × 100 = 40% (option 2).

The answer is (loss in baht, loss percent). ``check`` searches the loss percent in whole percents."""

from fractions import Fraction

PARAMS = {'cost': 19500, 'sale': 11700}
ANSWER = (7800, 40)
VARIANTS = [{'sale': 13650}, {'cost': 15600}, {'cost': 2400, 'sale': 2100}]


def solve(cost=19500, sale=11700):
    loss = cost - sale
    v = Fraction(loss * 100, cost)
    return (loss, int(v) if v.denominator == 1 else float(v))


def check(cost=19500, sale=11700):
    loss = sum(1 for _ in range(sale, cost))
    for k in range(0, 101):
        if k * cost == loss * 100:
            return (loss, k)
    return (loss, loss * 100 / cost)
