"""ข้อ 3 — (x⁶ − 1)/(x² − 1) = x⁴ + x² + 1 = (x² + x + 1)(x² − x + 1).

``check`` compares the values with each option; n is the exponent 6."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 2
VARIANTS = [{'n': 8}]


def solve(n=6):
    quotient = [1 if k % 2 == 0 else 0 for k in range(n - 1)]
    products = {2: ((1, 1, 1), (1, -1, 1)), 3: ((1, 1, 1), (-1, -1, 1)), 4: ((-1, 1, 1), (1, -1, 1))}
    for k, (p, q) in products.items():
        out = [0] * 5
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i + j] += a * b
        if out == quotient:
            return k
    return 1 if quotient == [-1, 0, 0, 0, 1] else 5


def check(n=6):
    options = {1: lambda x: x ** 4 - 1, 2: lambda x: (x * x + x + 1) * (x * x - x + 1),
               3: lambda x: (x * x + x + 1) * (x * x - x - 1), 4: lambda x: (x * x + x - 1) * (x * x - x + 1)}
    for k, f in options.items():
        if all(Fraction(x ** n - 1, x * x - 1) == f(x) for x in range(2, 10)):
            return k
    return 5

