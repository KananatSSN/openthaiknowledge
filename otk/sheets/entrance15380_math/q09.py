"""ข้อ 9 — ก 6 is in A ∩ B, in C and in B ∩ C; ข 5 is in A − B and 9 is in C.

``check`` writes the products out."""
from itertools import product

PARAMS = {'first': (6, 6), 'second': (5, 9)}
ANSWER = 'ก, ข'
VARIANTS = [{'first': (6, 9)}, {'second': (6, 9)}]
_A, _B, _C = {4, 5, 6, 7}, {4, 6, 8}, {3, 6, 9}


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(first=(6, 6), second=(5, 9)):
    (p, q), (s, t) = first, second
    return _label(p in _A and p in _B and q in _C and q in _B,
                  s in _A and (s not in _B and t in _C or t in _B and t not in _C))


def check(first=(6, 6), second=(5, 9)):
    return _label(first in set(product(_A & _B, _C)) & set(product(_A, _B & _C)),
                  second in set(product(_A - _B, _C)) | set(product(_A, _B - _C)))
