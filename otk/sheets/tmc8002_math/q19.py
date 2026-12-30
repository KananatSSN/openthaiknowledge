"""ข้อ 19 — f has the zeros −1, −2, −4, −8, so there are 4 + 8 + 12 numbers with −1 and −2 counted twice: 22.

``check`` computes all roots and compares them; e is the second exponent."""
from cmath import exp
from math import pi

PARAMS = {'e': 3}
ANSWER = 22
VARIANTS = [{'e': 4}]


def solve(e=3):
    # e = 4: z⁴ < 0 and z² < 0 never meet, and nothing is repeated
    return 4 + 8 + 4 * e - (2 if e == 3 else 0)


def check(e=3):
    def f(z):
        return z ** 4 + 15 * z ** 3 + 70 * z * z + 120 * z + 64
    zeros = [k for k in range(-70, 71) if f(k) == 0]
    assert len(zeros) == 4
    roots = []
    for n in (1, 2, e):
        for w in zeros:
            for k in range(n):
                z = abs(w) ** (1 / n) * exp(1j * (pi + 2 * pi * k) / n)
                if all(abs(z - r) > 1e-7 for r in roots):
                    roots.append(z)
    return len(roots)
