"""ข้อ 24 — the integrand is the derivative of (x + 1)(2x + 1)…(2566x + 1), so the integral is 2·3·…·2567 − 1 = 2567! − 1.

``n`` is the 2566. The answer is the k in k! − 1. ``check`` integrates the polynomials for small n, reads the step from n to n + 1 there
and follows it."""
from fractions import Fraction

PARAMS = {'n': 2566}
ANSWER = 2567
VARIANTS = [{'n': 1}, {'n': 5}, {'n': 40}]


def solve(n):
    return n + 1


def check(n):
    def times(p, q):
        out = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i + j] += a * b
        return out

    def integral(m):
        total = [0]
        for k in range(1, m + 1):                         # k times the product without its kth factor
            part = [k]
            for j in range(1, m + 1):
                if j != k:
                    part = times(part, [1, j])
            total = [a + b for a, b in zip(total + [0] * (len(part) - len(total)), part)]
        return sum(Fraction(c, i + 1) for i, c in enumerate(total))
    V = [integral(m) for m in range(1, 8)]
    assert all(b == (m + 2) * (a + 1) - 1 for m, (a, b) in enumerate(zip(V, V[1:]), 1))
    value = V[0]
    for m in range(1, n):
        value = (m + 2) * (value + 1) - 1
    k, f = 1, 1
    while f - 1 < value:
        k += 1
        f *= k
    return k if f - 1 == value else None
