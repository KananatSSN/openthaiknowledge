"""ข้อ 29 — The six regions outside A ∩ B ∩ C hold 6k ≤ 1000, so k = 166; at most n(A) = 166 + 332 + 4 = 502 and 251/500 gives 751.

``check`` runs through the regions A∩B only and A∩C only; N is n(S)."""
from fractions import Fraction

PARAMS = {'N': 1000}
ANSWER = 751
VARIANTS = [{'N': 700}]


def solve(N=1000):
    k = N // 6
    p = Fraction(3 * k + N - 6 * k, N)
    return p.numerator + p.denominator


def check(N=1000):
    best_k, best = 0, 0
    for k in range(1, N // 3 + 1):
        # a + ac = k, b + ab = 2k, c + bc = 3k
        for ab in range(2 * k + 1):
            outside = k + (2 * k - ab) + ab + 3 * k
            if outside <= N:
                size = k + ab + (N - outside)
                if k > best_k:
                    best_k, best = k, size
                elif k == best_k:
                    best = max(best, size)
    p = Fraction(best, N)
    return p.numerator + p.denominator
