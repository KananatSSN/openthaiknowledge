"""ข้อ 44 — Both x → (y → z) and y → (x → z) are ~x ∨ ~y ∨ z.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'order': 'xyz'}                       # x → (y → z)
ANSWER = '2'
VARIANTS = [{'order': 'xzy'}]


def solve(order='xyz'):
    return '2' if order == 'xyz' else '1, 4'


def check(order='xyz'):
    def imp(a, b):
        return not a or b
    V = list(product((True, False), repeat=3))

    def main(x, y, z):
        return imp(x, imp(y, z)) if order == 'xyz' else imp(x, imp(z, y))
    opts = (lambda x, y, z: imp(x, imp(z, y)), lambda x, y, z: imp(y, imp(x, z)), lambda x, y, z: imp(y, imp(z, x)),
            lambda x, y, z: imp(z, imp(x, y)), lambda x, y, z: imp(imp(x, z), y))
    return ', '.join(str(i) for i, f in enumerate(opts, 1) if all(f(*v) == main(*v) for v in V))
