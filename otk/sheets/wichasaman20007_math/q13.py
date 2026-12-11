"""ข้อ 13 — the square roots of 2i are ±(1 + i); real coefficients add their conjugates ±(1 − i). So
P = (x² − 2x + 2)(x² + 2x + 2) = x⁴ + 4 and P(1) = 5.

w = re + im·i (not a real number, so the four roots are distinct); P = x⁴ − 2Re(w)x² + |w|². ``check`` takes the
square roots numerically, multiplies the four linear factors and evaluates at x0."""
import cmath

PARAMS = {'w': (0, 2), 'x0': 1}
ANSWER = 5
TOL = 1e-9
VARIANTS = [{'w': (3, 4)}, {'w': (-3, 4)}, {'w': (0, 1), 'x0': 2}]


def solve(w=(0, 2), x0=1):
    re, im = w
    if im == 0:
        return None
    return x0 ** 4 - 2 * re * x0 ** 2 + re * re + im * im


def check(w=(0, 2), x0=1):
    s = cmath.sqrt(complex(*w))
    roots = [s, -s, s.conjugate(), -s.conjugate()]
    assert len({(round(r.real, 9), round(r.imag, 9)) for r in roots}) == 4
    p = 1
    for r in roots:
        p *= x0 - r
    assert abs(p.imag) < 1e-9
    return p.real
