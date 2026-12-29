"""ข้อ 18 — (ก) is false: the roots are ±√2 and 1 ± √2i, and √2 + i is not one; (ข) holds with 1 + 1 = 2.

``last`` is the last member of the set in (ก). The answer lists the true statements. ``check`` multiplies out
the factors of (ก) and squares and cubes the numbers of (ข)."""
from cmath import exp, pi, sqrt

PARAMS = {'last': (sqrt(2).real, 1)}
ANSWER = 'ข'
VARIANTS = [{'last': (1, -sqrt(2).real)}]


def solve(last=(sqrt(2).real, 1)):
    roots = [sqrt(2), -sqrt(2), 1 + sqrt(2) * 1j, complex(*last)]
    first = all(abs(x ** 4 - 2 * x ** 3 + x ** 2 + 4 * x - 6) < 1e-9 for x in roots)
    second = abs(exp(1j * pi / 3) ** 6 + exp(-1j * pi / 3) ** 6) <= 2 + 1e-9
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'


def check(last=(sqrt(2).real, 1)):
    poly = [1]
    for root in (sqrt(2), -sqrt(2), 1 + sqrt(2) * 1j, complex(*last)):
        poly = [a - root * b for a, b in zip([*poly, 0], [0, *poly])]
    first = all(abs(a - b) < 1e-9 for a, b in zip(poly, (1, -2, 1, 4, -6)))
    total = 0
    for s in (1, -1):
        a, b = 0.5, s * 0.75 ** 0.5
        cube = (a ** 3 - 3 * a * b * b, 3 * a * a * b - b ** 3)
        total += complex(*cube) * complex(*cube)
    return ', '.join(n for n, t in (('ก', first), ('ข', abs(total) <= 2 + 1e-9)) if t) or 'ไม่มี'
