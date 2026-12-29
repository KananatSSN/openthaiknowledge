"""ข้อ 4 — Every real number has an additive inverse, but 0 has no multiplicative inverse, so only (ก) is right as printed.

``nonzero`` adds the missing condition a ≠ 0. The answer lists the right statements. ``check`` looks for the inverses among fractions."""
from fractions import Fraction

PARAMS = {'nonzero': False}
ANSWER = 'ก'
VARIANTS = [{'nonzero': True}]


def solve(nonzero=False):
    return 'ก, ข' if nonzero else 'ก'


def check(nonzero=False):
    pool = {Fraction(p, q) for p in range(-6, 7) for q in range(1, 7)}
    some = [a for a in pool if abs(a) <= 6 and (a == 0 or abs(1 / a) <= 6)]
    true = ['ก'] if all(any(a + b == 0 for b in pool) for a in some) else []
    if all(any(a * b == 1 for b in pool) for a in some if a or not nonzero):
        true.append('ข')
    return ', '.join(true)
