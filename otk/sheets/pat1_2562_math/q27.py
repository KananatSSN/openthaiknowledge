"""ข้อ 27 — f(3) = 6, f(1) = 0, f(−1) = −2, f(−3) = 0 and f(2) = 4, f(0) = 0, f(−2) = 0; the sum is 8.

f(at) = value for the odd ``at``; the sum runs from −m to m. ``solve`` uses the closed form (n² + 2n)/2 + k on odd n;
``check`` applies the two rules step by step."""
from fractions import Fraction

PARAMS = {'at': 5, 'value': 16, 'm': 3}
ANSWER = 8
VARIANTS = [{'value': 0}, {'m': 6}, {'at': -3, 'value': 5, 'm': 4}]


def solve(at, value, m):
    k = value - Fraction(at * at + 2 * at, 2)
    odd = lambda n: Fraction(n * n + 2 * n, 2) + k
    return sum(odd(n) if n % 2 else odd(n + 1) - n for n in range(-m, m + 1))


def check(at, value, m):
    f = {at: value}
    for n in range(at + 2, m + 4, 2):
        f[n] = f[n - 2] + 2 * n
    for n in range(at, -m - 4, -2):
        f[n - 2] = f[n] - 2 * n
    for n in range(-m, m + 1):
        if n % 2 == 0:
            f[n] = f[n + 1] - n
    return sum(f[n] for n in range(-m, m + 1))
