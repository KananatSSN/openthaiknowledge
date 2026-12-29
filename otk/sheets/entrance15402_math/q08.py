"""ข้อ 8 — The identity is −2, and 4 + b + 2 = −2 gives b = −8.

``check`` searches for the identity and the inverse."""
PARAMS = {'c': 2}                               # a + b + c
ANSWER = -8
VARIANTS = [{'c': 1}]


def solve(c=2):
    return -2 * c - 4


def check(c=2):
    R = range(-30, 31)
    e = [e for e in R if all(a + e + c == a for a in R)]
    return next(b for b in R if 4 + b + c == e[0] and b + 4 + c == e[0])
