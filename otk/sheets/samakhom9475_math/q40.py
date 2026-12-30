"""ข้อ 40 — Each x in A has f(x) in f(A); but other x may share the value, so only statement 1 holds.

``check`` tests all functions from 3 to 3 members; one = True allows only one-to-one functions."""
from itertools import product

PARAMS = {'one': False}
ANSWER = '1'
VARIANTS = [{'one': True}]


def solve(one=False):
    return '1, 2' if one else '1'


def check(one=False):
    first = second = True
    for f in product(range(3), repeat=3):
        if one and len(set(f)) < 3:
            continue
        for mask in range(8):
            A = {x for x in range(3) if mask >> x & 1}
            image = {f[x] for x in A}
            back = {x for x in range(3) if f[x] in image}
            first &= A <= back
            second &= back <= A
    return ', '.join(k for k, ok in (('1', first), ('2', second)) if ok)
