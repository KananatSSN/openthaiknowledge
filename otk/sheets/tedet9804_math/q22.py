"""ข้อ 22 — A = 1, B = 6 and C = 7.

``check`` tries sums from below; n is the 252."""
from fractions import Fraction

PARAMS = {'n': 252}
ANSWER = 14
VARIANTS = [{'n': 180}]


def solve(n=252):
    best = 1 + 1 + n
    for A in range(1, best):
        for B in range(1, best - A):
            C, rest = divmod(A * n, B * B)
            if rest == 0:
                best = min(best, A + B + C)
    return best


def check(n=252):
    s = 3
    while True:
        for A in range(1, s - 1):
            for B in range(1, s - A):
                if Fraction(A, B * B * (s - A - B)) == Fraction(1, n):
                    return s
        s += 1

