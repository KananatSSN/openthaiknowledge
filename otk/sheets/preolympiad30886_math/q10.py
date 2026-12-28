"""ข้อ 10 — 256 = 2⁸ and 8 = 2³, so x = 3 and x² = 9.

``check`` tries x."""

PARAMS = {'n': 256}
ANSWER = 9
VARIANTS = [{'n': 16}, {'n': 65536}, {'n': 4}]


def solve(n=256):
    return ((n.bit_length() - 1).bit_length() - 1) ** 2


def check(n=256):
    return next(x * x for x in range(1, 7) if 2 ** 2 ** x == n)
