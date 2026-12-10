"""ข้อ II.5 — four-digit palindromes abba that are a product n(n + 1) of consecutive integers: only 6006 = 77·78, so 1.

The answer is the count. ``solve`` runs through the palindromes and tests n(n + 1) by an integer square root; ``check`` runs through n
and tests for a palindrome.
"""

from math import isqrt

PARAMS = {"digits": 4}
ANSWER = 1
VARIANTS = [{"digits": 2}, {"digits": 3}, {"digits": 6}]


def solve(digits=4):
    out = 0
    for v in range(10 ** (digits - 1), 10 ** digits):
        s = str(v)
        if s == s[::-1]:
            n = isqrt(v)
            out += n * (n + 1) == v
    return out


def check(digits=4):
    out, n = 0, 1
    while n * (n + 1) < 10 ** digits:
        s = str(n * (n + 1))
        out += len(s) == digits and s == s[::-1]
        n += 1
    return out
