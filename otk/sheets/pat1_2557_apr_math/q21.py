"""ข้อ 21 — z̄ = 3iz + 4 + 4i gives z = −2 + 2i. The first three hold; z(1 − i)³ = 8, not 8i: choice 4 is wrong.

The equation is z̄ − w = 3i(z − i), w = 1 + 4i. The answer lists the wrong choices. ``check`` solves for the parts of z from
trial values."""
PARAMS = {'w': 1 + 4j}
ANSWER = (4,)
VARIANTS = [{'w': 1 - 4j}, {'w': -3 + 0j}, {'w': 5 + 0j}]


def judge(z):
    i = 1j
    gaps = (z + z.conjugate() - i * (z - z.conjugate()), abs(z + 2) - 2, z.conjugate() ** 2 - 8 * i, z * (1 - i) ** 3 - 8 * i)
    return tuple(n for n, g in enumerate(gaps, 1) if abs(g) > 1e-9)


def solve(w):
    # a + 3b = Re w + 3 and 3a + b = −Im w
    p, q = w.real + 3, -w.imag
    return judge(complex((3 * q - p) / 8, (3 * p - q) / 8))


def check(w):
    g = lambda z: z.conjugate() - w - 3j * (z - 1j)
    c, u, v = g(0j), g(1 + 0j) - g(0j), g(1j) - g(0j)
    det = u.real * v.imag - u.imag * v.real
    z = complex((-c.real * v.imag + c.imag * v.real) / det, (-u.real * c.imag + u.imag * c.real) / det)
    assert abs(g(z)) < 1e-9
    return judge(z)
