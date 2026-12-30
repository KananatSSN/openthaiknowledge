"""ข้อ 14 — The product is x²⁰¹³ − 2²⁰¹³, two terms.

``check`` multiplies the polynomials; n is the 2012 and a the 2 that is subtracted."""
PARAMS = {'n': 2012, 'a': 2}
ANSWER = 2
VARIANTS = [{'n': 10, 'a': 3}]


def solve(n=2012, a=2):
    return 2 if a == 2 else n + 2                           # for a ≠ 2 no term cancels


def check(n=2012, a=2):
    c = [2 ** (n - k) for k in range(n + 1)]                # coefficient of x^k
    out = [0] * (n + 2)
    for k, v in enumerate(c):
        out[k + 1] += v
        out[k] -= a * v
    return sum(v != 0 for v in out)

