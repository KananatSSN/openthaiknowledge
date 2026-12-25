"""ข้อ 10 — ก: with u = log a, v = log c, log b = (u + v)/2, both sides are (v − u)/(uv(u + v)) times log² x: true. ข: (c + b)(c − b) = a², so the two
logarithms to base a add to 2: true.

ก uses b² = a^``m`` c^``n`` and ข uses c² − b² = a^``e``. The answer is (ก, ข). ``check`` puts numbers in."""
import math

PARAMS = {'m': 1, 'n': 1, 'e': 2}
ANSWER = (True, True)
VARIANTS = [{'n': 2}, {'e': 3}, {'m': 2, 'n': 2, 'e': 1}]


def solve(m, n, e):
    # ก needs log b half-way between log a and log c for every a, c; ข needs log_a(c + b) + log_a(c − b) = 2
    return m == 1 and n == 1, e == 2


def check(m, n, e):
    lg = lambda base, v: math.log(v) / math.log(base)
    first = second = True
    for a, c, x in ((2, 5, 3), (3, 7, 10), (6, 1.5, 2)):
        b = math.sqrt(a ** m * c ** n)
        first &= abs(lg(a, x) * (lg(b, x) - lg(c, x)) - lg(c, x) * (lg(a, x) - lg(b, x))) < 1e-9
    for a, k in ((3, 1.5), (5, 2), (4, 1.25)):            # k = c − b
        s = a ** e / k                                    # c + b
        second &= abs(lg(s, a) + lg(k, a) - 2 * lg(s, a) * lg(k, a)) < 1e-9
    return first, second
