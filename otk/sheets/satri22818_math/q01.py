"""ข้อ 1 — 108 = 2²·3³ and 1800 = 2³·3²·5² give a = 2, b = 3, c = 5: 16(a + b)²/(c² − b²) = 400/16 = 25.

The answer is the value. ``check`` searches a, b, c."""

from fractions import Fraction

PARAMS = {'m': 108, 'n': 1800, 'k': 16}
ANSWER = 25
VARIANTS = [{'k': 32}, {'m': 500, 'n': 9800}, {'k': 48}]
NOTE = 'Variant m = 500 = 2²·5³ with n = 9800 = 2³·5²·7² gives a = 2, b = 5, c = 7.'


def solve(m=108, n=1800, k=16):
    def fac(x):
        out, p = {}, 2
        while x > 1:
            while x % p == 0:
                out[p] = out.get(p, 0) + 1
                x //= p
            p += 1
        return out
    fm, fn = fac(m), fac(n)
    a = next(p for p, e in fm.items() if e == 2)
    b = next(p for p, e in fm.items() if e == 3)
    c = next(p for p in fn if p not in (a, b))
    v = Fraction(k * (a + b) ** 2, c * c - b * b)
    return int(v) if v.denominator == 1 else float(v)


def check(m=108, n=1800, k=16):
    for a in range(2, 50):
        for b in range(2, 50):
            if a * a * b ** 3 == m:
                for c in range(2, 50):
                    if a ** 3 * b * b * c * c == n:
                        v = Fraction(k * (a * a + 2 * a * b + b * b), c * c - b * b)
                        return int(v) if v.denominator == 1 else float(v)
    return None
