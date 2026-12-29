"""ข้อ 18 — A = {2, ±3i} and B = {±3, ±3i}, so {−3, 2, 3} is left.

``check`` tests whole complex numbers."""
PARAMS = {'k': 81}
ANSWER = '-3, 2, 3'
VARIANTS = [{'k': 16}]


def solve(k=81):
    r = round(k ** 0.25)
    A, B = {2, 3j, -3j}, {r, -r, r * 1j, -r * 1j}
    left = [z for z in A ^ B]
    return ', '.join(f'{complex(z).real:g}' if not complex(z).imag else f'{complex(z).imag:g}i'
                     for z in sorted(left, key=lambda z: (complex(z).imag, complex(z).real)))


def check(k=81):
    out = []
    for b in range(-9, 10):
        for a in range(-9, 10):
            z = complex(a, b)
            if (z ** 3 - 2 * z ** 2 + 9 * z - 18 == 0) != (z ** 4 == k):
                out.append(f'{a}' if not b else f'{b}i')
    return ', '.join(out)
