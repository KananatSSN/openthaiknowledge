"""ข้อ 16 — |64x − 20| is 4 or 46, so x = −26/64, 16/64, 24/64, 66/64: one negative number.

``check`` tests the 64ths; c is the 20."""
from fractions import Fraction

PARAMS = {'c': 20}
ANSWER = 'I < 0 < T < M < C'
VARIANTS = [{'c': 2}]


def solve(c=20):
    x = sorted((c - 46, c - 4, c + 4, c + 46))
    k = sum(v < 0 for v in x)
    names = ['I', 'T', 'M', 'C']
    return ' < '.join(names[:k] + ['0'] + names[k:])


def check(c=20):
    x = [Fraction(k, 64) for k in range(-640, 641) if abs(25 - abs(64 * Fraction(k, 64) - c)) == 21]
    assert len(x) == 4 and 0 not in x
    order = sorted(zip([*x, 0], ['I', 'T', 'M', 'C', '0']))
    return ' < '.join(n for _, n in order)
