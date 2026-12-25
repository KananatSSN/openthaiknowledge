"""ข้อ 24 — a = 16¹², b = 27¹², c = 25¹², so a < c < b and 1/a > 1/c > 1/b.

``e`` are the exponents of 2, 3 and 5. The answer is the order of the reciprocals from the largest. ``check`` uses logarithms."""
import math

PARAMS = {'e': (48, 36, 24)}
ANSWER = 'acb'
VARIANTS = [{'e': (60, 36, 24)}, {'e': (48, 24, 24)}, {'e': (10, 10, 10)}]


def solve(e):
    values = {n: b ** k for n, b, k in zip('abc', (2, 3, 5), e)}
    return ''.join(sorted(values, key=values.get))


def check(e):
    logs = [(-k * math.log(b), n) for n, b, k in zip('abc', (2, 3, 5), e)]
    return ''.join(n for _, n in sorted(logs, reverse=True))
