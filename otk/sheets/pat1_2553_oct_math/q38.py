"""ข้อ 38 — with n terms nd/2 = 56 − 36 = 20 and (n − 1)d = 38, so d = 2 and n = 20.

``odd``, ``even`` and ``gap`` are the 36, 56 and 38. ``check`` builds the sequences."""
from fractions import Fraction

PARAMS = {'odd': 36, 'even': 56, 'gap': 38}
ANSWER = 20
VARIANTS = [{'gap': 36}, {'gap': 39}, {'odd': 30, 'gap': 50}]


def solve(odd, even, gap):
    nd = 2 * (even - odd)
    return Fraction(nd, nd - gap)


def check(odd, even, gap):
    out = []
    for n in range(2, 101, 2):
        d = Fraction(gap, n - 1)
        first = Fraction(odd + even, n) - Fraction(gap, 2)
        a = [first + d * k for k in range(n)]
        if sum(a[::2]) == odd and sum(a[1::2]) == even:
            out.append(n)
    return out[0] if len(out) == 1 else None
