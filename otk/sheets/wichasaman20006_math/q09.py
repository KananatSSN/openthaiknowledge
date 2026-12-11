"""ข้อ 9 — (1 + x)(1 + 6x) − 1 = 7x + 6x², so the quotient is 7 + 6x → 7.

(1 + px)(1 + qx). ``check`` evaluates the quotient at tiny x from both sides."""

PARAMS = {'p': 1, 'q': 6}
ANSWER = 7
TOL = 1e-6
VARIANTS = [{'p': 2, 'q': 3}, {'p': -4, 'q': 1}, {'p': 5, 'q': 5}]


def solve(p=1, q=6):
    return p + q


def check(p=1, q=6):
    g = lambda x: ((1 + p * x) * (1 + q * x) - 1) / x
    return (g(1e-8) + g(-1e-8)) / 2
