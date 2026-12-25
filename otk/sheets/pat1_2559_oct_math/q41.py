"""ข้อ 41 — u₅ = 6 · (a₅ + a₁₀)/2 = 147 and u₈ = 9a₁₂ = 342 give d = 3, a₁ = 5; S₆₀ = 30(10 + 177) = 5610.

``check`` adds the terms of the two unit sequences and solves for a₁ and d."""
from fractions import Fraction

PARAMS = {'j': 5, 'uj': 147, 'k': 8, 'uk': 342, 'n': 60}
ANSWER = 5610
VARIANTS = [{'n': 20}, {'uk': 270}, {'j': 3, 'uj': 40, 'k': 6, 'uk': 154}]


def solve(j, uj, k, uk, n):
    p, q = Fraction(uj, j + 1), Fraction(uk, k + 1)      # the terms at positions 3j/2 and 3k/2
    d = (q - p) / Fraction(3 * (k - j), 2)
    a1 = p - (Fraction(3 * j, 2) - 1) * d
    return n * (2 * a1 + (n - 1) * d) / 2


def check(j, uj, k, uk, n):
    count = lambda i: (len(range(i, 2 * i + 1)), sum(m - 1 for m in range(i, 2 * i + 1)))
    (p, q), (r, s) = count(j), count(k)
    den = p * s - q * r
    a1, d = Fraction(uj * s - q * uk, den), Fraction(p * uk - r * uj, den)
    return sum(a1 + m * d for m in range(n))
