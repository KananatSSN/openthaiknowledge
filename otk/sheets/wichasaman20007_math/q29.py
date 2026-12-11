"""ข้อ 29 — ∫₀¹ p = a/3 + b/2 + c is an integer exactly when 3 | a and 2 | b: a ∈ {3, 6}, b ∈ {2, 4, 6}, c free.
That is 2·3·6/6³ = 1/6 = 2/12.

Coefficients from A, upper limit u. ``check`` integrates every polynomial exactly (Simpson's rule is exact for
quadratics)."""
from fractions import Fraction

PARAMS = {'A': (1, 2, 3, 4, 5, 6), 'u': 1}
ANSWER = Fraction(1, 6)
VARIANTS = [{'u': 2}, {'u': 3}, {'A': tuple(range(1, 11))}]


def solve(A=(1, 2, 3, 4, 5, 6), u=1):
    # a·u³/3 + b·u²/2 + c·u ∈ ℤ  ⇔  3 | a·u³ and 2 | b·u²
    na = sum(1 for a in A if a * u ** 3 % 3 == 0)
    nb = sum(1 for b in A if b * u ** 2 % 2 == 0)
    return Fraction(na * nb, len(A) ** 2)


def check(A=(1, 2, 3, 4, 5, 6), u=1):
    hits = 0
    for a in A:
        for b in A:
            for c in A:
                p = lambda x: a * x * x + b * x + c
                val = Fraction(u, 6) * (p(Fraction(0)) + 4 * p(Fraction(u, 2)) + p(Fraction(u)))
                hits += val.denominator == 1
    return Fraction(hits, len(A) ** 3)
