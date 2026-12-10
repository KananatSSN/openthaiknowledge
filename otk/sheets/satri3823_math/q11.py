"""ข้อ 11 — Annie bought at 480/1.2 = 400; Wiw sold to Om at 80% of 480 = 384: 16 baht apart.

The answer is the difference. ``check`` tries Annie's cost."""

from fractions import Fraction

PARAMS = {'price': 480, 'up': 20, 'down': 20}
ANSWER = 16
VARIANTS = [{'down': 10}, {'up': 50}, {'price': 600}]


def solve(price=480, up=20, down=20):
    cost = Fraction(price * 100, 100 + up)
    om = Fraction(price * (100 - down), 100)
    v = abs(cost - om)
    return int(v) if v.denominator == 1 else float(v)


def check(price=480, up=20, down=20):
    cost = next(c for c in range(1, price) if c * (100 + up) == price * 100)
    om = price - price * down / 100
    v = abs(cost - om)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
