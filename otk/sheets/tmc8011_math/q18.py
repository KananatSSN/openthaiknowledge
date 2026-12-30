"""ข้อ 18 — f − g is −x for rational x and x for irrational x, which is one-to-one and reaches every number.

``check`` uses the numbers a + b√2 with −3 ≤ a, b ≤ 3; times = True looks at f · g instead, which is always 0."""
from itertools import product

PARAMS = {'times': False}
ANSWER = 'หนึ่งต่อหนึ่ง, ทั่วถึง'
VARIANTS = [{'times': True}]


def solve(times=False):
    return 'ไม่หนึ่งต่อหนึ่ง, ไม่ทั่วถึง' if times else 'หนึ่งต่อหนึ่ง, ทั่วถึง'


def check(times=False):
    U = list(product(range(-3, 4), repeat=2))

    def h(v):
        a, b = v
        f, g = ((0, 0), v) if b == 0 else (v, (0, 0))
        if times:
            return (f[0] * g[0] + 2 * f[1] * g[1], f[0] * g[1] + f[1] * g[0])
        return (f[0] - g[0], f[1] - g[1])
    values = [h(v) for v in U]
    return ', '.join(('' if ok else 'ไม่') + n for n, ok in (('หนึ่งต่อหนึ่ง', len(set(values)) == len(U)), ('ทั่วถึง', set(values) == set(U))))
