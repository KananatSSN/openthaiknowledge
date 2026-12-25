"""ข้อ 28 — the terms are 1, 8, 3.6, 21, 6.2, 3.24, 19.2, 5.84: a(3) − a(1) = 13 is prime, 6.2 > 3.24 and 5.84 = 146/25.
All three statements hold.

The answer names the true statements. ``start`` is a(0) and ``claim`` the value in ค. ``check`` recurses downward in
floating point and tests primality by listing divisors."""
from fractions import Fraction

PARAMS = {'start': 1, 'claim': Fraction(146, 25)}
ANSWER = 'กขค'
VARIANTS = [{'start': 2}, {'start': 5}, {'start': 0, 'claim': Fraction(18, 5)}, {'start': 7}]


def solve(start, claim):
    a = [Fraction(start)]
    for _ in range(7):
        a.append(3 + 5 * a[-1] if a[-1] <= 5 else 2 + a[-1] / 5)
    d = a[3] - a[1]
    prime = d.denominator == 1 and d > 1 and all(d % k for k in range(2, int(d)))
    return ''.join(n for n, t in zip('กขค', (prime, a[4] > a[5], a[7] == claim)) if t)


def check(start, claim):
    def a(n):
        if n == 0:
            return float(start)
        prev = a(n - 1)
        return 3 + 5 * prev if prev <= 5 + 1e-12 else 2 + prev / 5
    d = a(3) - a(1)
    whole = abs(d - round(d)) < 1e-9
    prime = whole and [k for k in range(1, 400) if round(d) > 0 and round(d) % k == 0] == [1, round(d)]
    return ('ก' if prime else '') + ('ข' if a(4) - a(5) > 1e-9 else '') + ('ค' if abs(a(7) - claim) < 1e-9 else '')
