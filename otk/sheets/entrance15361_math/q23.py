"""ข้อ 23 — the cube roots of −8i are 2i and ±√3 − i; adding 2√3, the sizes are 4, √28 and 2, so two roots count.

``check`` finds the roots by Newton steps from many starts."""
from math import sqrt

PARAMS = {'m': 2, 'r': 2}
ANSWER = '3√3 + 1i'
VARIANTS = [{'m': -2}, {'m': 1}]


def _show(z):
    return f'{round(z.real / sqrt(3), 6) + 0.0:g}√3 {"-" if z.imag < 0 else "+"} {abs(round(z.imag, 6)):g}i'


def solve(m=2, r=2):
    # twice each real part over √3, and twice each imaginary part
    roots = [(2 * m, 2 * r), (2 * m + r, -r), (2 * m - r, -r)]
    keep = [(a, b) for a, b in roots if ((3 * a * a + b * b) / 4) ** 0.5 % 1 == 0]
    return _show(complex(sum(a for a, _ in keep) / 2 * sqrt(3), sum(b for _, b in keep) / 2))


def check(m=2, r=2):
    roots = []
    for i in range(7):
        for j in range(7):
            z = complex(i - 3.1, j - 2.9) + 2 * m
            for _ in range(200):
                w = z - m * sqrt(3)
                z -= (w ** 3 + 1j * r ** 3) / (3 * w * w + 1e-30)
            if all(abs(z - t) > 1e-6 for t in roots):
                roots.append(z)
    assert len(roots) == 3
    return _show(sum(z for z in roots if abs(abs(z) - round(abs(z))) < 1e-9))
