"""ข้อ 4 — p(x) = (x + 1)(x² − x + 2) and q(x) = (x − 1)(x² + x + 2), and q(k)'s quadratic equals p(k + 1)'s; the product telescopes to
(n + 1)n(n − 1)/6 = 84, so n = 8 and A = {8}.

The answer is the sum of A for target T. ``check`` multiplies p and q values directly."""

from fractions import Fraction

PARAMS = {'T': 84}
ANSWER = 8
VARIANTS = [{'T': 35}, {'T': 165}, {'T': 50}]


def solve(T=84):
    tot = 0
    n = 3
    while (n + 1) * n * (n - 1) // 6 <= T:
        if (n + 1) * n * (n - 1) == 6 * T:
            tot += n
        n += 1
    return tot


def check(T=84):
    p = lambda x: x ** 3 + x + 2
    q = lambda x: x ** 3 + x - 2
    tot = 0
    for n in range(3, 60):
        num = Fraction(1)
        for k in range(3, n + 1):
            num *= p(k)
        for k in range(2, n):
            num /= q(k)
        if num == T:
            tot += n
    return tot
