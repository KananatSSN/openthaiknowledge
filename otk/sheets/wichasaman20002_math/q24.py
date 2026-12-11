"""ข้อ 24 — b₁⋯b₁₀ = 2^(3(a₁ + … + a₁₀)) = 2¹⁵, so Σa = 10a₁ + 15 = 5 and a₁ = −1. Then bₙ = 2^(3aₙ) is geometric with b₁ = 1/8 and
ratio 2: the sum is (2¹⁰ − 1)/8 = 1023/8.

The answer is b₁ + … + b_N. ``check`` builds every term with exact fractions."""

from fractions import Fraction

PARAMS = {'N': 10, 'd': Fraction(1, 3), 'e': 15}
ANSWER = Fraction(1023, 8)
VARIANTS = [{'e': 45}, {'N': 4, 'd': Fraction(2, 3), 'e': 0}, {'N': 6, 'd': Fraction(1, 3), 'e': 3}]


def solve(N=10, d=Fraction(1, 3), e=15):
    a1 = (Fraction(e, 3) - d * N * (N - 1) / 2) / N
    b1, r = Fraction(2) ** int(3 * a1), Fraction(2) ** int(3 * d)
    assert 3 * a1 == int(3 * a1) and 3 * d == int(3 * d)
    return b1 * (r ** N - 1) / (r - 1)


def check(N=10, d=Fraction(1, 3), e=15):
    hits = []
    for k in range(-300, 301):
        a1 = Fraction(k, 3 * N)
        terms = [a1 + i * d for i in range(N)]
        if 3 * sum(terms) == e and all((3 * t).denominator == 1 for t in terms):
            hits.append(sum(Fraction(2) ** int(3 * t) for t in terms))
    return hits[0] if len(hits) == 1 else None
