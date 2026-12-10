"""ข้อ 15 — 4500 less 2% is 4410, and 10% more is 4851 (option 4).

The answer is Ko's selling price. ``check`` applies the changes in the other order."""

from fractions import Fraction

PARAMS = {'price': 4500, 'loss': 2, 'gain': 10}
ANSWER = 4851
VARIANTS = [{'gain': 20}, {'price': 5000}, {'price': 2000, 'loss': 5, 'gain': 15}]
TOL = 1e-9


def solve(price=4500, loss=2, gain=10):
    v = Fraction(price) * (100 - loss) / 100 * (100 + gain) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(price=4500, loss=2, gain=10):
    return price * (1 + gain / 100) * (1 - loss / 100)
