"""ข้อ 122 — |ā + b̄z| = |a + bz̄| = |z||a + bz̄| = |az + b|: option 1.

``check`` tests many numbers; real = True takes only z = 1 and z = −1."""
from cmath import exp

PARAMS = {'real': False}
ANSWER = '1'
VARIANTS = [{'real': True}]


def solve(real=False):
    # a real z equals its conjugate, so option 3 says the same as option 1
    return '1, 3' if real else '1'


def check(real=False):
    numbers = (1, -2, 1j, 2 - 1j, -1 + 3j)
    good = set('1234')
    for z in (1, -1) if real else (1, -1, 1j, exp(0.7j), exp(-2.2j)):
        for a in numbers:
            for b in numbers:
                a, b, z = complex(a), complex(b), complex(z)
                right, total = abs(a.conjugate() + b.conjugate() * z), abs(a) + abs(b)
                one, three = abs(a * z + b), abs(a * z.conjugate() + b)
                rules = {'1': one - right, '2': one - total, '3': three - right, '4': three - total}
                good = {k for k in good if abs(rules[k]) < 1e-9}
    return ', '.join(sorted(good))
