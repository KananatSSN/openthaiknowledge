"""ข้อ 13 — At x = 2 each of the 2013 terms is 2²⁰¹², so the remainder is 2013 · 2²⁰¹², none of the options.

``check`` divides with Horner's scheme; n is the 2012."""
PARAMS = {'n': 2012}
ANSWER = 'ไม่มี'
VARIANTS = [{'n': 1}]


def solve(n=2012):
    # (n + 1)2ⁿ is 2^(n + 1) only for n = 1
    return '2^(n + 1)' if n == 1 else 'ไม่มี'


def check(n=2012):
    rest = 0
    for k in range(n + 1):
        rest = rest * 2 + 2 ** k
    options = {'n + 1': n + 1, '2^n': 2 ** n, 'n': n, '2^(n + 1)': 2 ** (n + 1)}
    return ', '.join(k for k, v in options.items() if v == rest) or 'ไม่มี'
