"""ข้อ 2 — 2^(2^4) = 2¹⁶, and twice that is 2¹⁷.

``check`` computes the numbers; the answer is the exponent and inner is the exponent at the top."""
PARAMS = {'inner': 2}
ANSWER = 17
VARIANTS = [{'inner': 3}]


def solve(inner=2):
    return 2 ** 2 ** inner + 1


def check(inner=2):
    n = 2 ** (2 ** (2 ** inner))
    n, e = n + n, 0
    while n > 1:
        n, e = n // 2, e + 1
    return e

