"""ข้อ 6 — √(a²) = |a| ≠ a for a < 0; ∛((−a)³) = −a always; a > 0 has two real 4th roots, not four.

The third claim is "a has ``claim`` real n-th roots". The answer lists the true statements.
``check`` finds the n-th roots in the complex plane."""
import cmath
import math

PARAMS = {'a': 5, 'n': 4, 'claim': 4}
ANSWER = 'ข'
VARIANTS = [{'claim': 2}, {'n': 3, 'claim': 1}, {'a': 16, 'n': 6}]


def solve(a=5, n=4, claim=4):
    truth = {'ก': abs(-a) == -a, 'ข': True, 'ค': claim == (2 if n % 2 == 0 else 1)}
    return ', '.join(k for k, t in truth.items() if t)


def check(a=5, n=4, claim=4):
    roots = [cmath.rect(a ** (1 / n), 2 * math.pi * k / n) for k in range(n)]
    real = sum(abs(z.imag) < 1e-9 for z in roots)

    def cbrt(v):
        return math.copysign(abs(v) ** (1 / 3), v)

    truth = {'ก': math.isclose(math.sqrt((-a) ** 2), -a),
             'ข': all(math.isclose(cbrt((-x) ** 3), -x) for x in (a, -a, 0.3, -7.5)),
             'ค': real == claim}
    return ', '.join(k for k, t in truth.items() if t)
