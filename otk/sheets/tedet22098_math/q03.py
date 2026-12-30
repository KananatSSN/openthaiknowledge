"""ข้อ 3 — 0.3 is more than 0.297. The answer is the option number.

``check`` compares whole numbers; o lists the statements."""
from fractions import Fraction

PARAMS = {'o': ('quotient', 'mixed', 'larger', 'sum', 'digit')}
ANSWER = 3
VARIANTS = [{'o': ('larger', 'quotient', 'mixed', 'sum', 'digit')}]


def solve(o=('quotient', 'mixed', 'larger', 'sum', 'digit')):
    true = {'quotient': Fraction(896, 233) > 4, 'mixed': 134 + Fraction(7, 100) == Fraction(1347, 10), 'larger': Fraction(300, 297) > 1,
            'sum': Fraction(170 + 41, 1000) == Fraction(58, 100), 'digit': Fraction(6, 100) == Fraction(6, 10)}
    fit = [k for k, x in enumerate(o, 1) if true[x]]
    return fit[0] if len(fit) == 1 else None


def check(o=('quotient', 'mixed', 'larger', 'sum', 'digit')):
    wrong = {x for x, a, b in (('quotient', 896, 4 * 233 + 1), ('mixed', 13407, 13470), ('larger', 300, 298), ('sum', 211, 580), ('digit', 6, 60)) if a < b}
    left = [x for x in o if x not in wrong]
    return o.index(left[0]) + 1 if len(left) == 1 else None

