"""ข้อ 37 — 3(15 − k) = 2k gives k = 9, which is the tenth term, C(15, 9). (The key has the ninth.)

``check`` multiplies the brackets out in order."""
from math import comb

PARAMS = {'p': 3, 'q': 2}                       # (xᵖ + 1/x^q)¹⁵
ANSWER = '3'
VARIANTS = [{'p': 2, 'q': 3}]
_O = ((9, 8), (9, 9), (10, 9), (10, 10))        # (which term, r in C(15, r))


def solve(p=3, q=2):
    k = 15 * p // (p + q)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (k + 1, k)) or 'ไม่มี'


def check(p=3, q=2):
    row = [1]
    for _ in range(15):
        row = [a + b for a, b in zip([0] + row, row + [0])]
    at = [i for i in range(16) if p * (15 - i) - q * i == 0]
    return ', '.join(str(i) for i, (t, r) in enumerate(_O, 1) if at == [t - 1] and comb(15, r) == row[at[0]]) or 'ไม่มี'
