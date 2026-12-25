"""ข้อ 18 — a⁴ = 16 with a < 0 gives a = −2; b(1 + a + a² + a³) = −5b = 45, b = −9, a + b = −11.

f four times is ``p``x + ``q``. ``check`` tries whole numbers."""
from fractions import Fraction

PARAMS = {'p': 16, 'q': 45}
ANSWER = -11
VARIANTS = [{'q': 0}, {'p': 81, 'q': 40}, {'q': -25}]


def solve(p, q):
    a = -round(p ** 0.25)
    return a + Fraction(q, 1 + a + a * a + a ** 3)


def check(p, q):
    out = []
    for a in range(-10, 0):
        for b in range(-60, 61):
            f = lambda x: a * x + b
            if f(f(f(f(0)))) == q and f(f(f(f(1)))) == p + q:
                out.append(a + b)
    return out[0] if len(out) == 1 else None
