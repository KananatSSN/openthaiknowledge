"""ข้อ 21 — m = p⁶ and n = q¹⁰ with the same prime p = q, so the least common multiple is p¹⁰ with 11 divisors.

``check`` searches the numbers with these numbers of divisors; b is the 11."""
from math import gcd, lcm

PARAMS = {'b': 11}
ANSWER = 11
VARIANTS = [{'b': 5}]


def solve(b=11):
    return max(7, b)


def check(b=11):
    top = 60000
    count = [0] * top
    for d in range(1, top):
        for k in range(d, top, d):
            count[k] += 1
    left = [n for n in range(1, top) if count[n] == 7]
    right = [n for n in range(1, top) if count[n] == b]
    found = set()
    for m in left:
        for n in right:
            if gcd(m, n) > 1:
                v = lcm(m, n)
                assert v < top
                found.add(count[v])
    assert len(found) == 1
    return found.pop()

