"""ข้อ 5 — irreducible in Z[x]: 4x = 2·2x, 4x² − x = x(4x − 1), 2x² − x = x(2x − 1), 4x² − 1 = (2x − 1)(2x + 1) all factor; 2x² − c (c = 1)
is primitive with no rational root, so irreducible.

``solve`` uses content and the rational-root test; ``check`` searches for a factorization into two non-units with small
coefficients. The answer is the tuple of irreducible options. (c is the constant in option 5.)
"""

from fractions import Fraction
from itertools import product
from math import gcd

PARAMS = {"c": 1}
ANSWER = (5,)
VARIANTS = [{"c": 2}, {"c": 3}, {"c": 18}]


def _options(c):
    # coefficient tuples, constant term first
    return {1: (0, 4), 2: (0, -1, 4), 3: (0, -1, 2), 4: (-1, 0, 4), 5: (-c, 0, 2)}


def _irreducible(p):
    content = 0
    for a in p:
        content = gcd(content, a)
    if content > 1:
        return False                                       # a non-unit constant splits off
    if len(p) == 2:
        return True
    a0, a2 = p[0], p[-1]
    for num in range(1, abs(a0) + 1 if a0 else 1):
        if a0 and a0 % num:
            continue
        for den in range(1, abs(a2) + 1):
            if a2 % den:
                continue
            for r in (Fraction(num, den), Fraction(-num, den)):
                if sum(Fraction(a) * r ** i for i, a in enumerate(p)) == 0:
                    return False
    return not (a0 == 0)


def solve(c=1):
    return tuple(k for k, p in _options(c).items() if _irreducible(p))


def check(c=1):
    def mul(f, g):
        out = [0] * (len(f) + len(g) - 1)
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                out[i + j] += a * b
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return tuple(out)

    box = range(-20, 21)
    non_units = [(a,) for a in box if abs(a) > 1] + [(a, b) for a, b in product(box, repeat=2) if b != 0]
    out = []
    for k, p in _options(c).items():
        if not any(mul(f, g) == p for f in non_units for g in non_units if len(f) + len(g) - 1 == len(p)):
            out.append(k)
    return tuple(out)
