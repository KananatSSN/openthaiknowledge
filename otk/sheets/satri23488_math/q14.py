"""ข้อ 14 — after 10% off the bag sells for 2700, which is 125% of the cost: cost 2160. A member pays 85% (2550), a 450 discount and a
390 profit: statement 3 holds.

The answer is the true statement. ``check`` searches the cost."""

from fractions import Fraction

PARAMS = {'tag': 3000, 'off': 10, 'profit': 25, 'member': 15}
ANSWER = 3
VARIANTS = [{'member': 20}, {'profit': 20}, {'off': 5}]


def solve(tag=3000, off=10, profit=25, member=15):
    cost = Fraction(tag * (100 - off), 100 + profit)
    member_pay = Fraction(tag * (100 - member), 100)
    sts = [Fraction(tag * (100 - off), 100) == 2800, tag - member_pay == 750, member_pay - cost == 390, cost == 2400]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(tag=3000, off=10, profit=25, member=15):
    sale = tag * (1 - off / 100)
    cost = next(c / 100 for c in range(1, tag * 100) if abs(c / 100 * (1 + profit / 100) - sale) < 1e-9)
    mem = tag * (1 - member / 100)
    sts = [abs(sale - 2800) < 1e-9, abs(tag - mem - 750) < 1e-9, abs(mem - cost - 390) < 1e-9, abs(cost - 2400) < 1e-9]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
