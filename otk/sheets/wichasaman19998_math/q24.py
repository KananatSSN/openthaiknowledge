"""ข้อ 24 — with an even number of terms both sums share the factor a(1 − r²⁰): Σ = a(1 − r²⁰)/(1 − r) = 13 and
the alternating sum a(1 − r²⁰)/(1 + r) = 17. Dividing, (1 + r)/(1 − r) = 13/17, so r = −2/15.

The answer is r. ``check`` bisects on the ratio of the two sums, computed term by term."""

from fractions import Fraction

PARAMS = {'S': 13, 'T': 17, 'n': 20}
ANSWER = Fraction(-2, 15)
TOL = 1e-9
VARIANTS = [{'T': 11}, {'S': 5, 'T': 3}, {'S': 9, 'T': 10, 'n': 8}]


def solve(S=13, T=17, n=20):
    return Fraction(S - T, S + T)


def check(S=13, T=17, n=20):
    def ratio(r):                                     # S/T for this r (a cancels)
        terms = [r ** i for i in range(n)]
        return sum(terms) / sum((-1) ** i * t for i, t in enumerate(terms))
    lo, hi = -0.99, 0.99                              # S/T rises with r on (−1, 1)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ratio(mid) < S / T else (lo, mid)
    return lo
