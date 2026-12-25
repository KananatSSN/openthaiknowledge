"""ข้อ 36 — 100d = 505 − 205 = 300, d = 3; 10a + 135 = 205, a = 7. S₅₅ = 55·7 + 1485·3 = 4840.

``one`` and ``two`` are the 205 and 505, and ``n`` the 55. ``check`` adds the terms."""
from fractions import Fraction

PARAMS = {'one': 205, 'two': 505, 'n': 55}
ANSWER = 4840
VARIANTS = [{'n': 30}, {'two': 305}, {'one': 100, 'two': 50, 'n': 21}]


def solve(one, two, n):
    # Sₙ = pn² + qn: S₁₀ = 100p + 10q, S₂₀ = 400p + 20q
    p = Fraction(two - one, 200)
    q = Fraction(one, 10) - 10 * p
    return p * n * n + q * n


def check(one, two, n):
    for k in range(-400, 401):
        d = Fraction(k, 20)
        a = (one - sum(d * i for i in range(10))) / 10
        terms = [a + d * i for i in range(max(20, n))]
        if sum(terms[10:20]) == two:
            return sum(terms[:n])
    return None
