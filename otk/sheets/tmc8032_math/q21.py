"""ข้อ 21 — The factors are ±1, ±3, …, ±2567: 1284 minus signs and (1 · 3 ⋯ 2567)² = (2568!/(2¹²⁸⁴ · 1284!))², option E.

``check`` multiplies the factors and compares with the options exactly; N is the 2568."""
from math import factorial

PARAMS = {'N': 2568}
ANSWER = 'E'
VARIANTS = [{'N': 2566}]


def solve(N=2568):
    return 'E' if N // 2 % 2 == 0 else 'A'


def check(N=2568):
    product = 1
    for k in range(1, N + 1):
        product *= N + 1 - 2 * k
    h, f = N // 2, factorial(N)
    first = (f // factorial(h)) ** 2                   # over 2^N
    second = f * f                                     # over 2^(N + 1) · h! · (h + 1)!
    options = {'A': -first == product << N, 'C': product == 0, 'E': first == product << N,
               'B': -second == (product << (N + 1)) * factorial(h) * factorial(h + 1),
               'D': second == (product << (N + 1)) * factorial(h) * factorial(h + 1)}
    return ', '.join(k for k, ok in sorted(options.items()) if ok)
