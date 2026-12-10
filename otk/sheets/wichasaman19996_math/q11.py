"""ข้อ 11 — for 1 < x < 5, |x − 7| = 7 − x and |4x − 3| = 4x − 3, so 3x + 4 = 18 and x = 14/3.

The answer is the solution of |x − p| + |kx − q| = rhs in (lo, hi) (None unless one). ``check`` solves
every linear piece between the breakpoints."""

from fractions import Fraction

PARAMS = {'p': 7, 'k': 4, 'q': 3, 'rhs': 18, 'lo': 1, 'hi': 5}
ANSWER = Fraction(14, 3)
VARIANTS = [{'rhs': 15}, {'p': 9, 'rhs': 20}, {'k': 2, 'q': 1, 'rhs': 9}]


def solve(p=7, k=4, q=3, rhs=18, lo=1, hi=5):
    # On (lo, hi) with q/k ≤ lo and hi ≤ p: (p − x) + (kx − q) = rhs.
    assert Fraction(q, k) <= lo and hi <= p
    x = Fraction(rhs - p + q, k - 1)
    return x if lo < x < hi else None


def check(p=7, k=4, q=3, rhs=18, lo=1, hi=5):
    cuts = sorted({Fraction(-10 ** 6), Fraction(q, k), Fraction(p), Fraction(10 ** 6)})
    found = set()
    for a, b in zip(cuts, cuts[1:]):
        mid = (a + b) / 2
        s1 = 1 if mid > p else -1
        s2 = 1 if k * mid > q else -1
        coef, const = s1 + s2 * k, -s1 * p - s2 * q        # s1(x − p) + s2(kx − q)
        if coef:
            x = Fraction(rhs - const, coef)
            if a <= x <= b and abs(x - p) + abs(k * x - q) == rhs and lo < x < hi:
                found.add(x)
    return found.pop() if len(found) == 1 else None
