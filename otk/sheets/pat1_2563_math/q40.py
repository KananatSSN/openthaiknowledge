"""ข้อ 40 — a₂ = 7/2 and a₅ = 74/4 = 37/2 give d = 5, a₁ = −3/2, and S₅₀ = 25(−3 + 245) = 6050.

``check`` finds d in quarters by trial and adds the terms."""
from fractions import Fraction

PARAMS = {'s': 7, 't': 74, 'n': 50}
ANSWER = 6050
VARIANTS = [{'t': 50}, {'n': 21}, {'s': 10, 't': 8, 'n': 12}]


def solve(s, t, n):
    a2, a5 = Fraction(s, 2), Fraction(t, 4)
    d = (a5 - a2) / 3
    return n * (2 * (a2 - d) + (n - 1) * d) / 2


def check(s, t, n):
    for k in range(-240, 241):
        d = Fraction(k, 12)
        a1 = (s - 2 * d) / 2
        terms = [a1 + i * d for i in range(max(n, 8))]
        if terms[0] + terms[2] == s and terms[1] + terms[3] + terms[5] + terms[7] == t:
            return sum(terms[:n])
    return None
