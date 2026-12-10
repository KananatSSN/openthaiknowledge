"""ข้อ 7 — the goods cost 627.50 + 449.25 + 78.50 = 1155.25, 1097.49 after 5% off: about 1402.50 is left (option 2).

The answer is the nearest option. Amounts are in satang. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'money': 250000, 'items': ((5, 12550), (3, 14975), (2, 3925)), 'off': 5, 'opts': (134475, 140250, 141725, 144425)}
ANSWER = 2
VARIANTS = [{'off': 10, 'opts': (134475, 140250, 145992, 144425)}, {'money': 300000, 'opts': (190250, 140250, 141725, 144425)}, {'items': ((5, 12550), (3, 14975)), 'opts': (134475, 140250, 141725, 147710)}]


def solve(money=250000, items=((5, 12550), (3, 14975), (2, 3925)), off=5, opts=(134475, 140250, 141725, 144425)):
    spent = sum(n * p for n, p in items) * Fraction(100 - off, 100)
    left = money - spent
    return min(range(len(opts)), key=lambda i: abs(opts[i] - left)) + 1


def check(money=250000, items=((5, 12550), (3, 14975), (2, 3925)), off=5, opts=(134475, 140250, 141725, 144425)):
    left = money / 100 - sum(n * p / 100 for n, p in items) * (1 - off / 100)
    return min(range(len(opts)), key=lambda i: abs(opts[i] / 100 - left)) + 1
