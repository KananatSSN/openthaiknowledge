"""ข้อ 11 — 19/95 = 1/5 also when the 9 is struck out; the other fractions change their value.

``check`` strikes a common digit out of numerator and denominator; fractions are the options."""
from fractions import Fraction

PARAMS = {'fractions': ((12, 24), (23, 92), (15, 45), (19, 95), (16, 96))}
ANSWER = ((19, 95),)
VARIANTS = [{'fractions': ((26, 65), (12, 26), (49, 98))}]


def solve(fractions=((12, 24), (23, 92), (15, 45), (19, 95), (16, 96))):
    # the units of p = 10a + b equal the tens of q = 10b + c and p/q = a/c
    return tuple((p, q) for p, q in fractions if p % 10 == q // 10 and p * (q % 10) == q * (p // 10))


def check(fractions=((12, 24), (23, 92), (15, 45), (19, 95), (16, 96))):
    good = []
    for p, q in fractions:
        for i in (0, 1):
            for j in (0, 1):
                a, b = str(p), str(q)
                if a[i] == b[j] and b[1 - j] != '0' and Fraction(int(a[1 - i]), int(b[1 - j])) == Fraction(p, q) and (p, q) not in good:
                    good.append((p, q))
    return tuple(good)

