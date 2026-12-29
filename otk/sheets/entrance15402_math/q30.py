"""ข้อ 30 — A(−A − I) = I.

``check`` finds small whole matrices with A² + A + I = 0 and tests the options."""
from itertools import product

PARAMS = {'c': 1}                               # A² + cA + I = 0
ANSWER = '2'
VARIANTS = [{'c': 0}]


def solve(c=1):
    return '2' if c == 1 else '4'


def check(c=1):
    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])
    E, found = (1, 0, 0, 1), []
    for a in product(range(-3, 4), repeat=4):
        if all(x + c * y + e == 0 for x, y, e in zip(mul(a, a), a, E)):
            found.append(a)
    t = (lambda a: [x + e for x, e in zip(a, E)], lambda a: [-x - e for x, e in zip(a, E)], lambda a: a, lambda a: [-x for x in a])
    ok = [str(i) for i, f in enumerate(t, 1) if found and all(mul(a, f(a)) == E for a in found)]
    if any(a[0] * a[3] == a[1] * a[2] for a in found):
        ok.append('5')
    return ', '.join(ok)
