"""ข้อ 8 — 25! is a multiple of 3 · 23 = 69, so the remainder is that of −68, which is 1.

``check`` divides the number; c is the 68."""
PARAMS = {'c': 68}
ANSWER = 1
VARIANTS = [{'c': 50}]


def solve(c=68):
    return 69 - c


def check(c=68):
    n = 1
    for k in range(1, 26):
        n *= k
    return (n - c) % 69
