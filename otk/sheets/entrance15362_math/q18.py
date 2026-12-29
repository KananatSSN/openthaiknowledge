"""ข้อ 18 — (2ˣ − 3)(3ˣ − 4) = 0, so ab = log₂3 · log₃4 = 2; then 2·4ˣ = 5ˣ gives x = 1/(log₂5 − 2).

``check`` finds the roots of both equations by halving."""
from math import log

PARAMS = {'q': 4}
ANSWER = 3.1062837195053903
TOL = 1e-7
VARIANTS = [{'q': 8}, {'q': 16}]


def solve(q=4):
    k = log(q) / log(2)
    return log(k) / (log(k + 3) - 2 * log(k))


def check(q=4):
    def roots(f, lo, hi, n=4001):
        out, w = [], (hi - lo) / n
        for i in range(n):
            a, b = lo + i * w, lo + (i + 1) * w
            if f(a) * f(b) < 0:
                for _ in range(80):
                    m = (a + b) / 2
                    a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
                out.append(a)
        return out
    a, b = roots(lambda x: 6 ** x - 3 * 3 ** x - q * 2 ** x + 3 * q, -1, 4)
    k = a * b
    x, = roots(lambda x: (2 * x + 1) * log(k) - x * log(k + 3), -20, 20)
    return x
