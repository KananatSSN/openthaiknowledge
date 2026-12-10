"""ข้อ 12 — xₙ → x ⇔ every neighbourhood U of x holds xₙ for all n > N (a neighbourhood contains some (x − ε, x + ε), and each such
interval is a neighbourhood).

A proof item; the answer records the least N for U = (x − ε, x + ε) and xₙ = x + c/n ((c, ε) = (1, 10⁻³)): ⌊|c|/ε⌋ = 1000. ``check``
searches N directly over a window past the candidate.
"""

from fractions import Fraction

PARAMS = {"c": 1, "eps": Fraction(1, 1000)}
ANSWER = 1000
VARIANTS = [{"c": 3}, {"eps": Fraction(1, 7)}, {"c": -2, "eps": Fraction(3, 100)}]
NOTE = "A proof; recorded as the N that one neighbourhood requires for one convergent sequence."


def solve(c=1, eps=Fraction(1, 1000)):
    return int(abs(c) / eps)


def check(c=1, eps=Fraction(1, 1000)):
    def inside(n):
        return abs(Fraction(c, n)) < eps

    top = 10 ** 5
    N = top
    while N > 0 and inside(N):
        N -= 1
    return N
