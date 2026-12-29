"""ข้อ 7 — A function from A to A uses every member of A once: r₄ and r₅. In r₄ both 1 and 4 go to 1, so its inverse is no function.
(r₃ leaves out 3, so it is not a function from A to A.)

``check`` looks for repeated first and second members."""
from math import isqrt

PARAMS = {'whole': True}                        # the function must use all of A
ANSWER = '4'
VARIANTS = [{'whole': False}]
_A = (1, 2, 3, 4)


def _relations():
    return ([(x, isqrt(x)) for x in _A if isqrt(x) ** 2 == x], [(x, x * x) for x in _A if x * x in _A], [(1, 1), (2, 4), (4, 1)],
            [(1, 1), (2, 4), (3, 3), (4, 1)], [(1, 2), (2, 3), (3, 4), (4, 1)])


def solve(whole=True):
    return '4' if whole else '3, 4'


def check(whole=True):
    ok = []
    for i, r in enumerate(_relations(), 1):
        first, second = [x for x, y in r], [y for x, y in r]
        function = len(set(first)) == len(first) and (not whole or set(first) == set(_A))
        if function and len(set(second)) < len(second):
            ok.append(str(i))
    return ', '.join(ok)
