"""ข้อ 19 — selling at 84% of cost, 30 baht more gives 105%: 21% of cost is 30, so the price is 0.84 × 1000/7 = 120 baht.

The answer is the selling price. ``check`` tries prices."""

from fractions import Fraction

PARAMS = {'loss': 16, 'gain': 5, 'more': 30}
ANSWER = 120
VARIANTS = [{'more': 42}, {'gain': 12, 'more': 56}, {'loss': 20, 'more': 50}]


def solve(loss=16, gain=5, more=30):
    cost = Fraction(more * 100, gain + loss)
    v = cost * (100 - loss) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(loss=16, gain=5, more=30):
    for p in range(1, 10 ** 4):
        cost = p * 100 / (100 - loss)
        if abs((p + more) - cost * (100 + gain) / 100) < 1e-9:
            return p
    return None
