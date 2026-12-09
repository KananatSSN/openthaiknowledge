"""ข้อ 1 — aₙ = (3n − 1)/bⁿ (b = 3): the exponential beats the linear numerator, so aₙ → 0: ลู่เข้าสู่ 0.

The answer is ("converges", 0) or ("diverges", "DNE"). ``check`` evaluates aₙ at n = 10⁴ through logarithms.
"""

import math

PARAMS = {"b": 3.0}
ANSWER = ("converges", 0.0)
VARIANTS = [{"b": 1.0}, {"b": 0.5}, {"b": 2.0}]
TOL = 1e-9


def solve(b=3.0):
    return ("converges", 0.0) if b > 1 else ("diverges", "DNE")


def check(b=3.0):
    n = 10 ** 4
    log_a = math.log(3 * n - 1) - n * math.log(b)
    return ("converges", 0.0) if log_a < -30 else ("diverges", "DNE")
