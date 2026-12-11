"""ข้อ 7 — the term C(10, r)(x²)^(10 − r)(2/x³)^r has exponent 20 − 5r, zero at r = 4: C(10, 4)·2⁴ = 3360.

(x^p + c/x^q)ⁿ. ``check`` expands the power term by term in a dictionary of exponents."""
import math

PARAMS = {'n': 10, 'p': 2, 'c': 2, 'q': 3}
ANSWER = 3360
VARIANTS = [{'n': 6, 'p': 1, 'c': 1, 'q': 2}, {'n': 9, 'p': 2, 'c': 3, 'q': 1}, {'n': 5, 'p': 1, 'q': 1}]


def solve(n=10, p=2, c=2, q=3):
    if (p * n) % (p + q):
        return 0
    r = p * n // (p + q)
    return math.comb(n, r) * c ** r


def check(n=10, p=2, c=2, q=3):
    poly = {0: 1}
    for _ in range(n):
        nxt = {}
        for e, v in poly.items():
            nxt[e + p] = nxt.get(e + p, 0) + v
            nxt[e - q] = nxt.get(e - q, 0) + v * c
        poly = nxt
    return poly.get(0, 0)
