"""ข้อ 2 — i¹⁰¹ = i (101 ≡ 1 mod 4) and 101! is a multiple of 4, so i^(101!) = 1: the sum is 1 + i.

The answer is iⁿ + i^(n!) as (real, imaginary). ``solve`` reduces the exponents mod 4 by reasoning
(n! ≡ 0 mod 4 once n ≥ 4); ``check`` computes n! itself and multiplies i out by its cycle."""

from math import factorial

PARAMS = {'n': 101}
ANSWER = (1, 1)
VARIANTS = [{'n': 3}, {'n': 2}, {'n': 50}]

_CYCLE = ((1, 0), (0, 1), (-1, 0), (0, -1))


def solve(n=101):
    a = _CYCLE[n % 4]
    f = 0 if n >= 4 else {0: 1, 1: 1, 2: 2, 3: 6}[n] % 4
    b = _CYCLE[f]
    return (a[0] + b[0], a[1] + b[1])


def check(n=101):
    z = 1j ** (n % 4) + 1j ** (factorial(n) % 4)
    return (round(z.real), round(z.imag))
