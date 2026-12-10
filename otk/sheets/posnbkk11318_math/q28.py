"""ข้อ 28 — with N chicks in k cages, 4N/(k(k + 4)) = 8 and 4N/((k + 4)(k + 8)) = 6, so (k + 8)/k = 4/3, k = 24 and N = 2·24·28 = 1344.

The answer is N for drops d₁ = 8 and d₂ = 6 with 4 cages added each time. ``check`` tries cage counts."""

from fractions import Fraction

PARAMS = {'d1': 8, 'd2': 6, 'add': 4}
ANSWER = 1344
VARIANTS = [{'d1': 9, 'd2': 6}, {'d1': 10, 'd2': 8}, {'add': 2, 'd1': 6, 'd2': 4}]


def solve(d1=8, d2=6, add=4):
    k = Fraction(2 * add * d2, d1 - d2)
    v = d1 * k * (k + add) / add
    return int(v) if v.denominator == 1 else float(v)


def check(d1=8, d2=6, add=4):
    for k in range(1, 10000):
        for N in (d1 * k * (k + add) // add,):
            if N % k == 0 and N % (k + add) == 0 and N % (k + 2 * add) == 0 \
                    and N // k - N // (k + add) == d1 and N // (k + add) - N // (k + 2 * add) == d2:
                return N
    return None
