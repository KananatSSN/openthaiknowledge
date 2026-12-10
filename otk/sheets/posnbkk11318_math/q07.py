"""ข้อ 7 — a = (√3 − 1)/2 satisfies 2a² + 2a − 1 = 0; reducing the numerator and the denominator modulo that gives b = 5 exactly, so ⌊b⌋ = 5.

The answer is ⌊b⌋ for numerator coefficients c (4a⁵ + 4a⁴ − 4a³ − 2a² + 11a − 5). ``solve`` reduces modulo 2a² + 2a − 1; ``check`` works in
ℚ(√3) directly."""

from fractions import Fraction

PARAMS = {'c': (4, 4, -4, -2, 11, -5)}
ANSWER = 5
VARIANTS = [{'c': (4, 4, -4, -2, 11, -4)}, {'c': (0, 0, 0, 1, 0, 0)}, {'c': (1, 0, 0, 0, 0, 7)}]


def solve(c=(4, 4, -4, -2, 11, -5)):
    import math
    # polynomials as coefficient lists, lowest degree first, reduced mod 2a^2 + 2a - 1 (a^2 = (1 - 2a)/2)
    def red(poly):
        poly = [Fraction(v) for v in poly]
        while len(poly) > 2:
            top = poly.pop()
            k = len(poly) - 2          # top * a^(k+2) = top * a^k * (1 - 2a)/2
            poly[k] += top / 2
            poly[k + 1] -= top
        return poly + [Fraction(0)] * (2 - len(poly))
    num = red(list(reversed(c)))
    den = red([0, -1, 0, 2])
    # (n0 + n1 a)/(d0 + d1 a) = e0 + e1 a: solve (e0 + e1 a)(d0 + d1 a) = n0 + n1 a with a^2 = 1/2 - a
    d0, d1 = den
    n0, n1 = num
    # (e0 d0 + e1 d1/2) + (e0 d1 + e1 d0 - e1 d1) a
    det = d0 * (d0 - d1) - d1 * d1 / 2
    e0 = (n0 * (d0 - d1) - n1 * d1 / 2) / det
    e1 = (d0 * n1 - d1 * n0) / det
    # value e0 + e1 (√3 - 1)/2 = (e0 - e1/2) + (e1/2) √3
    p, q = e0 - e1 / 2, e1 / 2
    s = q * q * 3
    r = Fraction(math.isqrt(int(s * 10 ** 30)), 10 ** 15)
    v = p + (r if q >= 0 else -r)
    fl = math.floor(v)
    cand = [fl - 1, fl, fl + 1]
    # exact floor: largest k with p + q√3 >= k
    def ge(k):
        lhs = k - p                     # q√3 >= lhs
        if q >= 0:
            return lhs <= 0 or 3 * q * q >= lhs * lhs
        return lhs <= 0 and 3 * q * q <= lhs * lhs
    return max(k for k in cand if ge(k))


def check(c=(4, 4, -4, -2, 11, -5)):
    import math
    class Q3:
        def __init__(s, p, q=0):
            s.p, s.q = Fraction(p), Fraction(q)
        def __add__(s, o):
            o = o if isinstance(o, Q3) else Q3(o)
            return Q3(s.p + o.p, s.q + o.q)
        def __mul__(s, o):
            o = o if isinstance(o, Q3) else Q3(o)
            return Q3(s.p * o.p + 3 * s.q * o.q, s.p * o.q + s.q * o.p)
        def inv(s):
            n = s.p * s.p - 3 * s.q * s.q
            return Q3(s.p / n, -s.q / n)
    a = Q3(Fraction(-1, 2), Fraction(1, 2))
    pw = [Q3(1)]
    for _ in range(5):
        pw.append(pw[-1] * a)
    num = Q3(0)
    for k, co in enumerate(reversed(c)):
        num = num + pw[k] * co
    den = pw[3] * 2 + pw[1] * -1
    b = num * den.inv()
    lo = math.floor(float(b.p + b.q * Fraction(173205080756887729, 10 ** 17))) - 1
    k = lo
    while True:
        lhs = k + 1 - b.p
        ok = (b.q >= 0 and (lhs <= 0 or 3 * b.q * b.q >= lhs * lhs)) or (b.q < 0 and lhs <= 0 and 3 * b.q * b.q <= lhs * lhs)
        if not ok:
            return k
        k += 1
