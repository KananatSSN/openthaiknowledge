"""ข้อ 17 — 2xy/(x + y) + 2/(x + y). The answer is the option number.

``check`` computes with fractions; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ('2xy', '2xy+2', '2x-y+2', 'xx+yy', 'xx-2y')}
ANSWER = 2
VARIANTS = [{'o': ('2xy+2', '2xy', '2x-y+2', 'xx+yy', 'xx-2y')}]


def solve(o=('2xy', '2xy+2', '2x-y+2', 'xx+yy', 'xx-2y')):
    return o.index('2xy+2') + 1


def check(o=('2xy', '2xy+2', '2x-y+2', 'xx+yy', 'xx-2y')):
    f = {'2xy': lambda x, y: 2 * x * y, '2xy+2': lambda x, y: 2 * x * y + 2, '2x-y+2': lambda x, y: 2 * x - y + 2, 'xx+yy': lambda x, y: x * x + y * y, 'xx-2y': lambda x, y: x * x - 2 * y}

    def par(x, y):
        return 2 * x * y / (x + y)
    P = [(Fraction(x), Fraction(y)) for x in range(1, 6) for y in range(1, 6)]
    ok = [k for k, s in enumerate(o, 1) if all(f[s](x, y) / (x + y) == par(x, y) + par(1 / x, 1 / y) for x, y in P)]
    return ok[0] if len(ok) == 1 else None

