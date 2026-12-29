"""ข้อ 38 — y′ = (x + 3)(x − 1) changes from + to − at −3 and from − to + at 1: a maximum, then a minimum. A constant is missing until a point is known.

``check`` tests the statements with two curves of the family."""
PARAMS = {'s': 1}                               # the slope, or its opposite
ANSWER = '5'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '5' if s == 1 else '2, 4'


def check(s=1):
    def f(x, c):
        return s * (x ** 3 / 3 + x * x - 3 * x) + c
    e = 1e-4
    curves = {c: all(abs((f(x + e, c) - f(x - e, c)) / (2 * e) - s * (x * x + 2 * x - 3)) < 1e-6 for x in range(-5, 5)) for c in (0, 7)}
    one = all(curves.values())                  # more than one curve fits
    a, b = 2, 5
    two = all(abs(x ** 3 / 3 + x * x - 3 * x - a ** 3 / 3 - a * a + 3 * a + b - f(x, b - f(a, 0))) < 1e-9 for x in range(-4, 5))

    def peak(x, sign):
        return all(sign * f(x, 0) > sign * f(x + h, 0) for h in (-0.2, -0.1, 0.1, 0.2))
    t = (one, two, one, peak(-3, 1) and peak(1, -1), peak(-3, -1) and peak(1, 1))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
