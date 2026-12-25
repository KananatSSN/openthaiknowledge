"""ข้อ 20 — g(x) = f(4x) = 8x − 5 and g(h(1)) = −21 gives h(1) = −2. With x = 1 + c: (1 + c)²(c − 2) = 0, c = 2 and h(2) = 14.
f(14) = 23 (ก), and 14 + g(2) = 25, not 35: only ก.

``rem`` is the remainder and ``claims`` the 23 and 35. ``check`` expands h and divides g ∘ h by x − 1."""
from fractions import Fraction

PARAMS = {'rem': -21, 'claims': (23, 35)}
ANSWER = 'ก'
VARIANTS = [{'claims': (23, 25)}, {'rem': 107, 'claims': (207, 100)}, {'claims': (0, 25)}]


def solve(rem, claims):
    p = lambda x: x ** 3 - 3 * x * x - 2
    h1 = Fraction(rem + 5, 8)
    c = next(c for c in range(1, 100) if p(1 + c) == h1)
    top = p(2 * c)                                       # h(c) = p(c + c)
    return ('ก' if 2 * top - 5 == claims[0] else '') + ('ข' if top + 8 * c - 5 == claims[1] else '') or 'ไม่มี'


def check(rem, claims):
    for c in range(1, 100):
        h = (1, 3 * c - 3, 3 * c * c - 6 * c, c ** 3 - 3 * c * c - 2)          # (x + c)³ − 3(x + c)² − 2
        gh = [8 * v for v in h]
        gh[3] -= 5
        carry = 0
        for v in gh:                                     # synthetic division by x − 1
            carry = carry + v
        if carry == rem:
            value = ((h[0] * c + h[1]) * c + h[2]) * c + h[3]
            out = ('ก' if 2 * value - 5 == claims[0] else '') + ('ข' if value + (2 * (4 * c) - 5) == claims[1] else '')
            return out or 'ไม่มี'
    return None
