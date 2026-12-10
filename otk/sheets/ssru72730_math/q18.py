"""ข้อ 5.1 (digest 18) — x/(kx² + 1)² (k = 2) = x·Σ(−1)ⁿ(n + 1)(kx²)ⁿ = Σ(−1)ⁿ(n + 1)kⁿx^{2n+1} = x − 4x³ + 12x⁵ − 32x⁷ + ….

The answer is the coefficients of x, x³, x⁵, x⁷. ``check`` takes Taylor coefficients by the Cauchy integral (buu73246 ``_conv``).
"""

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"k": 2.0}
ANSWER = (1.0, -4.0, 12.0, -32.0)
VARIANTS = [{"k": 1.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-9


def solve(k=2.0):
    return tuple((-1) ** n * (n + 1) * k ** n for n in range(4))


def check(k=2.0):
    c = taylor(lambda z: z / (k * z * z + 1) ** 2, 0.0, 8, rho=0.3 / max(1.0, abs(k)) ** 0.5)
    return (c[1], c[3], c[5], c[7])
