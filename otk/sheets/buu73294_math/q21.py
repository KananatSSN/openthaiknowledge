"""ข้อ 19 — A = C²/(4π), so dA/dt = C · (dC/dt)/(2π) = 8 · 3/(2π) = 12/π cm² per minute.

The answer is dA/dt for circumference C and rate q. ``check`` differentiates A(C(t)) numerically."""

PARAMS = {'C': 8.0, 'q': 3.0}
ANSWER = 3.819718634205488
VARIANTS = [{'C': 20.0}, {'q': 0.5}, {'C': 2.0, 'q': 7.0}]
TOL = 1e-6


def solve(C=8.0, q=3.0):
    import math
    return C * q / (2 * math.pi)


def check(C=8.0, q=3.0):
    import math
    from otk.sheets.buu73217_math._num import deriv
    area = lambda t: math.pi * ((C + q * t) / (2 * math.pi)) ** 2
    return deriv(area, 0.0)
