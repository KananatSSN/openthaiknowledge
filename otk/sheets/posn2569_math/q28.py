"""ข้อ 28 — ck = (c + 4)(k − 8) = (c + 8)(k − 14) gives k = 2c + 8 and 4k = 7c + 56, so c = 24, k = 56 and 1344 chicks.

The answer is the total for two steps of e₁, e₂ new cages dropping the share by d₁, then d₂ more. ``check`` tries c and k."""

from fractions import Fraction

PARAMS = {'e1': 4, 'd1': 8, 'e2': 4, 'd2': 6}
ANSWER = 1344
VARIANTS = [{'d2': 4}, {'e2': 2, 'd2': 3}, {'e1': 2, 'd1': 4, 'e2': 6, 'd2': 6}]
NOTE = "'ลดลงจากเดิมอีก 6 ตัว' is read as 6 fewer than after the first step (14 below the original share)."


def solve(e1=4, d1=8, e2=4, d2=6):
    # e1 k - d1 c = e1 d1 ; E k - D c = E D  with E = e1 + e2, D = d1 + d2
    E, D = e1 + e2, d1 + d2
    det = e1 * (-D) - (-d1) * E
    k = Fraction(e1 * d1 * (-D) - (-d1) * E * D, det)
    c = Fraction(e1 * E * D - E * e1 * d1, det)
    v = c * k
    return int(v) if v.denominator == 1 else float(v)


def check(e1=4, d1=8, e2=4, d2=6):
    for c in range(1, 3000):
        for k in range(1, 3000):
            N = c * k
            if N % (c + e1) == 0 and N // (c + e1) == k - d1 and N % (c + e1 + e2) == 0 and N // (c + e1 + e2) == k - d1 - d2:
                return N
    return None
