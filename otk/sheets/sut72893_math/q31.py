"""ข้อ 31–33 — สัมประสิทธิ์ aₙ ของพหุนามแมคลอรีนของ sin(kx) (k = 2): 0 for even n, (−1)^{(n−1)/2}kⁿ/n! for odd n.

ข้อ 31: a₁ = 2. ``check`` computes the Taylor coefficient by the Cauchy integral on the circle |x| = 1/2.
"""

import cmath
import math

PARAMS = {"k": 2.0, "n": 1}
ANSWER = 2.0
VARIANTS = [{"n": 4}, {"n": 7}, {"k": -3.0, "n": 3}]
TOL = 1e-9


def solve(k=2.0, n=1):
    if n % 2 == 0:
        return 0.0
    return (-1) ** ((n - 1) // 2) * k ** n / math.factorial(n)


def check(k=2.0, n=1):
    rho, m = 0.5, 256
    total = sum(cmath.sin(k * rho * cmath.exp(2j * math.pi * j / m)) * cmath.exp(-2j * math.pi * j * n / m) for j in range(m))
    return round((total / m / rho ** n).real, 12)
