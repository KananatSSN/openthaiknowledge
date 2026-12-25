"""ข้อ 35 — with the logarithms A, B, C, D: AC = BD, so AC/B + BD/C + CA/D + DB/A = D + A + B + C, and the product is e⁰ = 1.

``abc`` are any a, b, c; d follows. ``check`` evaluates the printed product."""
import math

PARAMS = {'abc': (2, 3, 5)}
ANSWER = 1
VARIANTS = [{'abc': (7, 2, 3)}, {'abc': (10, 10, 4)}, {'abc': (1.5, 2, 6)}]


def solve(abc):
    A, B, C = map(math.log, abc)
    D = A * C / B
    return math.exp((A * C / B - D) + (B * D / C - A) + (C * A / D - B) + (D * B / A - C))


def check(abc):
    a, b, c = abc
    lo, hi = 1.0000001, 1e9
    for _ in range(300):
        d = math.sqrt(lo * hi)
        lo, hi = (d, hi) if math.log(a, b) * math.log(c, d) > 1 else (lo, d)
    d = lo
    return a ** (math.log(c, b) - 1) * b ** (math.log(d, c) - 1) * c ** (math.log(a, d) - 1) * d ** (math.log(b, a) - 1)
