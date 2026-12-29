"""ข้อ 6 — With C inside A − B, n(A) = 2n(B) + 2n(C); the three facts leave 3·n(B − A) + 14 = 20, so n(B − A) = 2.

``check`` tries every size of the four regions."""
from fractions import Fraction

PARAMS = {'union': 20, 'part': 7, 'times': 2}
ANSWER = 2
VARIANTS = [{'union': 23}, {'part': 4}, {'union': 21, 'times': 1}]


def solve(union=20, part=7, times=2):
    return Fraction(union - times * part, times + 1)


def check(union=20, part=7, times=2):
    found = set()
    for both in range(part + 1):
        c = part - both
        for b_only in range(union + 1):
            a = union - b_only
            if a >= both + c and a == times * (both + b_only + c):
                found.add(b_only)
    size, = found
    return size
