"""ข้อ 2 — aₙ = aⁿ/3^{n+1} (a = −7): |a/3| > 1 so |aₙ| → ∞: ลู่ออก. (|a| < 3: → 0; a = 3: constant 1/3; a = −3: oscillates.)

The answer is ("converges", limit) or ("diverges", "DNE"). ``check`` evaluates a₁₀₀₀ and a₁₀₀₁ through logarithms and signs.
"""

import math

PARAMS = {"a": -7.0}
ANSWER = ("diverges", "DNE")
VARIANTS = [{"a": 2.0}, {"a": 3.0}, {"a": -3.0}]
TOL = 1e-9


def solve(a=-7.0):
    if abs(a) < 3:
        return ("converges", 0.0)
    if a == 3:
        return ("converges", 1 / 3)
    return ("diverges", "DNE")


def check(a=-7.0):
    def term(n):
        mag = n * math.log(abs(a)) - (n + 1) * math.log(3)
        sign = 1 if a > 0 or n % 2 == 0 else -1
        return sign, mag

    (s1, m1), (s2, m2) = term(1000), term(1001)
    if m1 < -30 and m2 < -30:
        return ("converges", 0.0)
    if s1 == s2 and abs(m1 - m2) < 1e-12 and m1 < 30:
        return ("converges", s1 * math.exp(m1))
    return ("diverges", "DNE")
