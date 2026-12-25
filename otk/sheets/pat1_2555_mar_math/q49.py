"""ข้อ 49 — ab = 21b and ba = 12b: 310·21b − 465·12b = 930b = 2790, so b = 3, a = 6 and the sum is 9.

2790 is ``total``. ``check`` tries the two-digit numbers."""
from fractions import Fraction

PARAMS = {'total': 2790}
ANSWER = 9
VARIANTS = [{'total': 930}, {'total': 1860}, {'total': 3720}]


def solve(total):
    return 3 * Fraction(total, 310 * 21 - 465 * 12)


def check(total):
    out = []
    for n in range(11, 100):
        a, b = divmod(n, 10)
        if b and a == 2 * b and 310 * n - 465 * int(str(n)[::-1]) == total:
            out.append(a + b)
    return out[0] if len(out) == 1 else None
