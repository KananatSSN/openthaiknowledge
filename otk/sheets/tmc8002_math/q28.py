"""ข้อ 28 — f(f(x)) = x at 2/3, 2/5 and 4/5: three values.

``check`` tests all fractions with small denominators; n is the number of steps, 2 here."""
from fractions import Fraction

PARAMS = {'n': 2}
ANSWER = 3
VARIANTS = [{'n': 3}]


def solve(n=2):
    # the n-fold tent has 2ⁿ pieces, each crossing y = x once; 0 is left out
    return 2 ** n - 1


def check(n=2):
    def f(x):
        return 2 * x if 2 * x <= 1 else 2 * (1 - x)
    found = set()
    for d in range(2, 2 ** n + 2):
        for k in range(1, d):
            x = y = Fraction(k, d)
            for _ in range(n):
                y = f(y)
            if x == y:
                found.add(x)
    return len(found)
