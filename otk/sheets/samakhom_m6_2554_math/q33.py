"""ข้อ 33 — u = z − 1/z satisfies u² − u + 2 = 0, and (z + 1/z)² = u² + 4 = u + 2 = (5 ± i√7)/2, of size √8: ⁴√8.

In general the equation is z⁴ − ``c``z³ + cz + 1 = 0. ``check`` finds the four roots."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 8 ** 0.25
VARIANTS = [{'c': 2}, {'c': 0}, {'c': Fraction(5, 2)}]


def solve(c):
    return float(4 * c * c + 4) ** 0.25


def check(c):
    c = float(c)
    f = lambda z: z ** 4 - c * z ** 3 + c * z + 1
    Z = [(0.4 + 0.9j) ** k for k in range(4)]
    for _ in range(500):
        for i in range(4):
            bottom = 1
            for j in range(4):
                if j != i:
                    bottom *= Z[i] - Z[j]
            Z[i] -= f(Z[i]) / bottom
    sizes = [abs(z + 1 / z) for z in Z]
    return sizes[0] if max(sizes) - min(sizes) < 1e-9 else None
