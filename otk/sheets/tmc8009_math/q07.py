"""ข้อ 7 — Without the two zeros the number must be a square: 5527201 = 2351².

``check`` takes whole square roots; numbers are the options."""
from math import isqrt

PARAMS = {'numbers': (544288200, 550840300, 551310800, 552720100, 562164700)}
ANSWER = (552720100,)
VARIANTS = [{'numbers': (144, 150, 1600)}]


def solve(numbers=(544288200, 550840300, 551310800, 552720100, 562164700)):
    out = []
    for n in numbers:
        m, p, square = n, 2, True
        while p * p <= m:
            e = 0
            while m % p == 0:
                m, e = m // p, e + 1
            square, p = square and e % 2 == 0, p + 1
        if square and m == 1:
            out.append(n)
    return tuple(out)


def check(numbers=(544288200, 550840300, 551310800, 552720100, 562164700)):
    return tuple(n for n in numbers if isqrt(n) ** 2 == n)

