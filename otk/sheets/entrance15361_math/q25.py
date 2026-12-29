"""ข้อ 25 — aₙ → (1/2)/(p/3) and, multiplying by the conjugates, bₙ → 2√n/(2√(qn)) = 1/√q.

``check`` takes a very large n, with bₙ written without subtraction."""
from math import sqrt

PARAMS = {'p': 3, 'q': 3}
ANSWER = 1.0773502691896257
VARIANTS = [{'q': 4}, {'p': 6}]


def solve(p=3, q=3):
    return 3 / (2 * p) + 1 / sqrt(q)


def check(p=3, q=3):
    n = 10 ** 12
    a = (n * n * (n + 1) // 2) / (p * n * (n + 1) * (2 * n + 1) // 6)
    b = (sqrt(n + 2) + sqrt(n + 1)) / (sqrt(q * n + 2) + sqrt(q * n + 1))
    return a + b
