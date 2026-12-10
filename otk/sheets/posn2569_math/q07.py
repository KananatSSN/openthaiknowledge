"""ข้อ 7 — a = (√3 − 1)/2 satisfies 2a² + 2a − 1 = 0, and the numerator minus 5(2a³ − a) is (2a² + 2a − 1)(2a³ − 6a + 5), so b = 5
exactly and ⌊b⌋ = 5.

The answer is ⌊b⌋ for numerator and denominator coefficients (highest power first). ``solve`` works exactly in ℚ(√3); ``check``
uses 60-digit decimals."""

from fractions import Fraction

PARAMS = {'num': (4, 4, -4, -2, 11, -5), 'den': (2, 0, -1, 0)}
ANSWER = 5
VARIANTS = [{'num': (4, 4, -4, -2, 11, -6)}, {'num': (4, 4, -4, -2, 12, -5)}, {'num': (4, 4, -4, 0, 11, -5)}]


def solve(num=(4, 4, -4, -2, 11, -5), den=(2, 0, -1, 0)):
    import math
    # numbers x + y√3 as pairs of Fractions
    mul = lambda p, q: (p[0] * q[0] + 3 * p[1] * q[1], p[0] * q[1] + p[1] * q[0])
    a = (Fraction(-1, 2), Fraction(1, 2))
    def ev(co):
        acc = (Fraction(0), Fraction(0))
        for c in co:
            acc = mul(acc, a)
            acc = (acc[0] + c, acc[1])
        return acc
    n, d = ev(num), ev(den)
    nd = d[0] * d[0] - 3 * d[1] * d[1]
    x, y = mul(n, (d[0], -d[1]))
    x, y = x / nd, y / nd
    def ge(k):          # x + y√3 >= k ?
        lhs = k - x     # need y√3 >= lhs
        if y >= 0:
            return lhs <= 0 or 3 * y * y >= lhs * lhs
        return lhs <= 0 and 3 * y * y <= lhs * lhs
    k = math.floor(float(x) + float(y) * math.sqrt(3)) + 2
    while not ge(k):
        k -= 1
    return k


def check(num=(4, 4, -4, -2, 11, -5), den=(2, 0, -1, 0)):
    from decimal import Decimal, getcontext
    getcontext().prec = 80
    a = (Decimal(3).sqrt() - 1) / 2
    ev = lambda co: sum(Decimal(c) * a ** (len(co) - 1 - i) for i, c in enumerate(co))
    b = ev(num) / ev(den)
    b = b.quantize(Decimal(1).scaleb(-50))
    return int(b.to_integral_value(rounding="ROUND_FLOOR"))
