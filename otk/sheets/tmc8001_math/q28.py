"""ข้อ 28 — f ∘ f has four straight pieces; they meet y = x at 0 (outside), 2/5, 2/3 and 4/5: three values.

``check`` tests the fractions with denominators up to 40; n is the number of times f is used."""
from fractions import Fraction

PARAMS = {'n': 2}
ANSWER = 3
VARIANTS = [{'n': 3}]


def solve(n=2):
    return 2 ** n - 1


def check(n=2):
    found = set()
    for q in range(2, 41):
        for p in range(1, q):
            x = v = Fraction(p, q)
            for _ in range(n):
                v = 2 * v if 2 * v <= 1 else 2 * (1 - v)
            if v == x:
                found.add(x)
    return len(found)
