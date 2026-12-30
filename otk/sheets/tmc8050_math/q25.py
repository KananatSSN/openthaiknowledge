"""ข้อ 25 — The sum is half of 2¹¹/11!, that is 1024/11!, so m + n = 1035.

``check`` adds the fractions and searches for n; N is the 11."""
from fractions import Fraction
from math import factorial, gcd

PARAMS = {'N': 11}
ANSWER = 1035
VARIANTS = [{'N': 9}]


def solve(N=11):
    return 2 ** (N - 1) + N


def check(N=11):
    total = sum(Fraction(1, factorial(k) * factorial(N - k)) for k in range((N + 1) // 2))
    found = []
    for n in range(1, 40):
        m = total * factorial(n)
        if m.denominator == 1 and gcd(m.numerator, n) == 1:
            found.append(m.numerator + n)
    assert len(found) == 1
    return found[0]
