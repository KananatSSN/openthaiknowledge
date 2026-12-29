"""ข้อ 2 — ก is an equivalence, ข is a tautology (p or ∼p), and the determinant 3x² is positive somewhere, so ค is wrong.

The determinant is |cx 1; x² 2x| with c = 2 in the paper. The answer lists the correct statements.
``check`` uses bit-mask truth tables and samples the determinant."""
from itertools import product

PARAMS = {'c': 2}
ANSWER = 'ก, ข'
VARIANTS = [{'c': 0}, {'c': 1}, {'c': -3}]


def solve(c=2):
    rows = list(product((True, False), repeat=3))
    first = all((not (p or q) or r) == ((not p or r) and (not q or r)) for p, q, r in rows)
    second = all((not p or (q and r)) or (p or q) for p, q, r in rows)
    third = not 2 * c - 1 > 0                    # det = (2c − 1)x²
    return ', '.join(k for k, t in (('ก', first), ('ข', second), ('ค', third)) if t)


def check(c=2):
    p, q, r, one = 0b11110000, 0b11001100, 0b10101010, 0b11111111
    first = (one ^ (p | q)) | r == ((one ^ p) | r) & ((one ^ q) | r)
    second = ((one ^ p) | (q & r)) | (p | q) == one
    third = not any(c * x * 2 * x - x * x > 0 for x in (i / 10 for i in range(-50, 51)))
    return ', '.join(k for k, t in (('ก', first), ('ข', second), ('ค', third)) if t)
