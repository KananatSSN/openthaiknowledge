"""ข้อ 43 — 8!/2⁴ = 2520, 1·2·8·8 = 128 and 5·4 = 2·10; THAT round a circle gives 3 orders, not 6.

``check`` counts step by step and lists the circles."""
from itertools import permutations, product
from math import comb

PARAMS = {'claim': 6}
ANSWER = '(1), (2), (3)'
VARIANTS = [{'claim': 3}]


def solve(claim=6):
    return '(1), (2), (3), (4)' if claim == 3 else '(1), (2), (3)'


def check(claim=6):
    codes = sum(a == 1 and b in (3, 4) for a, b, c, d in product(range(8), repeat=4))
    pairs = sum(1 for a in range(5) for b in range(a))
    circles = {min(p[k:] + p[:k] for k in range(4)) for p in permutations('THAT')}
    t = (comb(8, 2) * comb(6, 2) * comb(4, 2) == 2520, codes == 128, len(list(product(range(5), range(4)))) == 2 * pairs, len(circles) == claim)
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v)
