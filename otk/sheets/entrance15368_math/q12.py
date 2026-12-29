"""ข้อ 12 — A = {3, 3^(−2/3)} and B = {3^(1/3)}, so C = {3^(4/3), 3^(−1/3)}.

``check`` tests thirds as exponents in the printed equations."""
from fractions import Fraction as F

PARAMS = {'k': 9}
ANSWER = '-1/3, 4/3'                            # the exponents of 3
VARIANTS = [{'k': 3 ** 4}, {'k': 3 ** 10}]


def solve(k=9):
    # 3t² = t + n, n = log₃ k
    n = next(n for n in range(20) if 3 ** n == k)
    r = F(round((1 + 12 * n) ** 0.5))
    return ', '.join(str((1 + s * r) / 6 + F(1, 3)) for s in (-1, 1))


def check(k=9):
    ts = [F(i, 3) for i in range(-30, 31)]
    A = [t for t in ts if abs((3.0 ** float(t)) ** (3 * float(t)) / (k * 3.0 ** float(t)) - 1) < 1e-9]
    B = [t for t in ts if abs(3.0 ** float(t) * float(t) - 3.0 ** float(t) / 3) < 1e-9]
    return ', '.join(map(str, sorted(a + b for a in A for b in B)))
