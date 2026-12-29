"""ข้อ 37 — ln √(x³e^(x²)) = (3 ln x + x²)/2, with the derivative 3/(2x) + x.

``check`` takes differences and tests the options."""
from math import e, exp, log, sqrt

PARAMS = {'n': 3}                               # xⁿ
ANSWER = '1'
VARIANTS = [{'n': 2}]


def solve(n=3):
    return '1' if n == 3 else 'ไม่มี'


def check(n=3):
    def f(x):
        return log(sqrt(x ** n * exp(x * x)))
    h, ok = 1e-5, []
    F = (lambda x: 3 / (2 * x) + x, lambda x: 1 / (2 * x ** 3) + x, lambda x: 1 / sqrt(x ** n * exp(x * x)),
         lambda x: 3 * x * log(x) + 3 * x / 2, lambda x: 3 / (2 * x) + x * x / (2 * e))
    for i, g in enumerate(F, 1):
        if all(abs((f(x + h) - f(x - h)) / (2 * h) - g(x)) < 1e-6 for x in (0.5, 1, 2)):
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
