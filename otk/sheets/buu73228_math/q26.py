"""ข้อ 18 — V = πr²h with r = 32: dh/dt = (dV/dt)/(π · 32²) = −32/(1024π), so the level falls at 1/(32π) ≈ 0.00995 cm per minute.

The answer is the rate the level falls (cm/min) for diameter d and leak rate q. ``check`` differentiates V⁻¹ numerically."""

PARAMS = {'d': 64.0, 'q': 32.0}
ANSWER = 0.009947183943243459
VARIANTS = [{'d': 32.0}, {'q': 100.0}, {'d': 20.0, 'q': 5.0}]
TOL = 1e-6


def solve(d=64.0, q=32.0):
    import math
    return q / (math.pi * (d / 2) ** 2)


def check(d=64.0, q=32.0):
    import math
    from otk.sheets.buu73217_math._num import deriv
    h_of_V = lambda V: V / (math.pi * (d / 2) ** 2)
    return -deriv(lambda t: h_of_V(1e5 - q * t), 1.0)
