"""ข้อ 19 — 3/4, 2/4, 2/5. The answer is the option number.

``check`` compares in twentieths; o lists the orders (h, w, s)."""
from fractions import Fraction

PARAMS = {'o': ('hws', 'hsw', 'whs', 'swh', 'shw')}
ANSWER = 5
VARIANTS = [{'o': ('hws', 'shw', 'whs', 'swh', 'hsw')}]


def solve(o=('hws', 'hsw', 'whs', 'swh', 'shw')):
    part = {'h': Fraction(2, 4), 'w': Fraction(2, 5), 's': Fraction(3, 4)}
    return o.index(''.join(sorted(part, key=part.get, reverse=True))) + 1


def check(o=('hws', 'hsw', 'whs', 'swh', 'shw')):
    drunk = {'h': 20 // 4 * 2, 'w': 20 // 5 * 2, 's': 20 // 4 * 3}
    fit = [k for k, t in enumerate(o, 1) if drunk[t[0]] > drunk[t[1]] > drunk[t[2]]]
    return fit[0]

