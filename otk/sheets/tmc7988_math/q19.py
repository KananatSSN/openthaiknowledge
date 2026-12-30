"""ข้อ 19 — p is odd, so the digit cut off is the last one; of 25641, 25643, 25647, 25649 only 25643 is prime and it leaves 7.

``check`` puts a digit into 2564 at every place; m is the 13."""
from math import isqrt

PARAMS = {'m': 13}
ANSWER = 7
VARIANTS = [{'m': 11}]


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def solve(m=13):
    found = [p for p in range(25641, 25650, 2) if prime(p)]
    assert len(found) == 1
    return found[0] % m


def check(m=13):
    s, found = '2564', set()
    for i in range(5):
        for d in '0123456789':
            t = s[:i] + d + s[i:]
            if t[0] != '0' and prime(int(t)):
                found.add(int(t))
    assert len(found) == 1
    return found.pop() % m

