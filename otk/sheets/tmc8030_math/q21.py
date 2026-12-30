"""ข้อ 21 — (1 − a/100)(1 + c/100) = 1 − b/100 gives ac = 100(−a + b + c), so ac/(−a + b + c) = 100.

``check`` tests the options for several bags; of_cost = True takes a % of the cost instead of the marked price."""
from fractions import Fraction

PARAMS = {'of_cost': False}
ANSWER = 'ac/(−a + b + c)'
VARIANTS = [{'of_cost': True}]


def solve(of_cost=False):
    # with a mark-up of a % on the cost: ab = 100(a − b − c), none of the options
    return 'ไม่มี' if of_cost else 'ac/(−a + b + c)'


def check(of_cost=False):
    options = {'ab/(a + b − c)': lambda a, b, c: (a * b, a + b - c), 'bc/(a − b + c)': lambda a, b, c: (b * c, a - b + c),
               'bc/(−a + b + c)': lambda a, b, c: (b * c, -a + b + c), 'ac/(−a + b + c)': lambda a, b, c: (a * c, -a + b + c),
               'ac/(a − b + c)': lambda a, b, c: (a * c, a - b + c)}
    good = []
    for name, f in options.items():
        values = set()
        for a, b in ((40, 10), (50, 20), (30, 7)):
            price = Fraction(1000)
            cost = price / (1 + Fraction(a, 100)) if of_cost else price * (100 - a) / 100
            c = (price * (100 - b) / 100 / cost - 1) * 100
            top, bottom = f(a, b, c)
            values.add(top / bottom if bottom else None)
        if len(values) == 1 and None not in values:
            good.append(name)
    return ', '.join(good) or 'ไม่มี'
