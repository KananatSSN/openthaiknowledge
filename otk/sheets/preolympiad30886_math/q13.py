"""ข้อ 13 — √(x²) = |x| always; the other two need a and b not negative (a = b = −1 breaks them).

The answer lists what holds over all reals, tested on ±n. ``check`` uses complex roots."""
import math

PARAMS = {'n': 2}
ANSWER = 'ก'
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 1}]


def solve(n=2):
    def real(v):
        return v >= 0                            # √v is a real number

    first = all(math.isqrt(x * x) == abs(x) for x in (-n, 0, n))
    quotient = real(-n / -n) and real(-n)
    product = real(-n * -n) and real(-n)
    truth = {'ก': first, 'ข': quotient, 'ค': product, 'ง': first and quotient and product}
    return ', '.join(k for k, t in truth.items() if t)


def check(n=2):
    def root(v):
        return complex(v) ** 0.5

    values = [v for v in range(-n, n + 1) if v]
    first = all(abs(root(x * x) - abs(x)) < 1e-9 for x in values)
    quotient = all(abs(root(a / b) - root(a) / root(b)) < 1e-9 for a in values for b in values)
    product = all(abs(root(a * b) - root(a) * root(b)) < 1e-9 for a in values for b in values)
    truth = {'ก': first, 'ข': quotient, 'ค': product, 'ง': first and quotient and product}
    return ', '.join(k for k, t in truth.items() if t)
