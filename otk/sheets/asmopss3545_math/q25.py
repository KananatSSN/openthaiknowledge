"""ข้อ 25 — 56 terms start with 1, 35 with 2, 20 with 3: the 120th is the 9th that starts with 4, 4689. The key gives the last three digits, 689.

``solve`` counts the terms by leading digits; ``check`` lists them."""
from math import comb

PARAMS = {'k': 120}
ANSWER = 4689
VARIANTS = [{'k': 100}]


def solve(k=120):
    out, d = 0, 1
    for left in (3, 2, 1, 0):
        while k > comb(9 - d, left):
            k, d = k - comb(9 - d, left), d + 1
        out, d = 10 * out + d, d + 1
    return out


def check(k=120):
    terms = [n for n in range(1234, 6790) if '0' not in str(n) and all(a < b for a, b in zip(str(n), str(n)[1:]))]
    assert terms[:3] == [1234, 1235, 1236] and terms[-1] == 6789
    return terms[k - 1]
