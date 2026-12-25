"""ข้อ 13 — ก: z² = 14/5 + 27i/5 has the size √37, so |z| = ⁴√37: wrong. ข: x + yi = (5 − 2i)(4 + i) = 22 − 3i, x + y = 19: wrong.

``size4`` is what ก says about |z|⁴ (37² as printed) and ``total`` the 15. The answer is (ก, ข). ``solve`` uses fractions; ``check`` complex
numbers."""
from fractions import Fraction

PARAMS = {'size4': 1369, 'total': 15}
ANSWER = (False, False)
VARIANTS = [{'size4': 37}, {'total': 19}, {'size4': 37, 'total': 19}]


def solve(size4, total):
    mul = lambda u, v: (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def div(u, v):
        n = v[0] ** 2 + v[1] ** 2
        a, b = mul(u, (v[0], -v[1]))
        return Fraction(a, n), Fraction(b, n)
    parts = [div((2, 1), (2, -1)), div((3, 4), (1, 2)), div((5, 15), (3, -1))]
    re, im = map(sum, zip(*parts))
    p = (0, 1)
    for n in (1, 2, 3, 4):
        p = mul(p, (n, 1))
    p = mul((-5, 2), p)
    return re * re + im * im == size4, (p[0] + p[1]) == 10 * total


def check(size4, total):
    w = (2 + 1j) / (2 - 1j) + (3 + 4j) / (1 + 2j) + (5 + 15j) / (3 - 1j)
    z = w ** 0.5
    v = (-5 + 2j) / (10 / (1j * (1j + 1) * (1j + 2) * (1j + 3) * (1j + 4)))
    return abs(abs(z) ** 4 - size4) < 1e-9, abs(v.real + v.imag - total) < 1e-9
