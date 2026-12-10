"""ข้อ 31–33 — สัมประสิทธิ์ aₙ ของพหุนามแมคลอรีนของ ln(1 + kx) (k = 2): aₙ = (−1)^{n+1}kⁿ/n.

ข้อ 31: a₁ = 2. ``check`` computes the Taylor coefficient by the Cauchy integral on a circle of radius
1/(2k) (a discrete Fourier sum of the complex logarithm).
"""

import cmath
import math

PARAMS = {"k": 2.0, "n": 1}
ANSWER = 2.0
VARIANTS = [{"n": 4}, {"n": 8}, {"k": -3.0, "n": 3}]
TOL = 1e-9


def solve(k=2.0, n=1):
    return (-1) ** (n + 1) * k ** n / n


def check(k=2.0, n=1):
    rho = 1 / (2 * abs(k))
    m = 256
    total = sum(cmath.log(1 + k * rho * cmath.exp(2j * math.pi * j / m)) * cmath.exp(-2j * math.pi * j * n / m)
                for j in range(m))
    return (total / m / rho ** n).real
