"""ข้อ 15 — ก: the two geometric series give a/b + b/a: true. ข: Sₙ = kn², aₙ = k(2n − 1): true.

ก claims (a² + b²)/(ab) times ``t`` and ข claims (2m − ``s``)/(2n − ``s``). The answer is (ก, ข). ``check`` adds terms."""
from fractions import Fraction

PARAMS = {'t': 1, 's': 1}
ANSWER = (True, True)
VARIANTS = [{'t': 2}, {'s': -1}, {'t': 3, 's': 0}]


def solve(t, s):
    return t == 1, s == 1


def check(t, s):
    first = second = True
    for a in range(1, 5):
        for b in range(1, 5):
            total = sum((a ** n + b ** n) / (a + b) ** n for n in range(1, 200))
            first &= abs(total - t * (a * a + b * b) / (a * b)) < 1e-9
    terms = [Fraction(3 * n * n - 3 * (n - 1) ** 2) for n in range(1, 9)]          # sums 3n²
    assert len({y - x for x, y in zip(terms, terms[1:])}) == 1
    for m in range(1, 9):
        for n in range(1, 9):
            if m != n:
                second &= terms[m - 1] * (2 * n - s) == terms[n - 1] * (2 * m - s)
    return first, second
