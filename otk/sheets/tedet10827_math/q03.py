"""ข้อ 3 — 4⁶ = 2¹². The answer is the option number.

``check`` computes both sides; o lists the options as exponents of both sides."""
from fractions import Fraction

PARAMS = {'o': ('25^2+25^2=5^8', '2^6/2^8=2^2', '3^4+3^4+3^4=3^12', '4^3*4^3=2^12', '5^2*5^3*5^4=5^24')}
ANSWER = 4
VARIANTS = [{'o': ('4^3*4^3=2^12', '2^6/2^8=2^2', '3^4+3^4+3^4=3^12', '25^2+25^2=5^8', '5^2*5^3*5^4=5^24')}]


def solve(o=('25^2+25^2=5^8', '2^6/2^8=2^2', '3^4+3^4+3^4=3^12', '4^3*4^3=2^12', '5^2*5^3*5^4=5^24')):
    # only products of equal bases just add the exponents: 4³ · 4³ = 4⁶ = (2²)⁶
    return o.index('4^3*4^3=2^' + str(2 * (3 + 3))) + 1


def check(o=('25^2+25^2=5^8', '2^6/2^8=2^2', '3^4+3^4+3^4=3^12', '4^3*4^3=2^12', '5^2*5^3*5^4=5^24')):
    def value(s):
        if '+' in s:
            return sum(value(p) for p in s.split('+'))
        if '/' in s:
            a, b = s.split('/')
            return value(a) / value(b)
        v = Fraction(1)
        for p in s.split('*'):
            b, e = p.split('^')
            v *= int(b) ** int(e)
        return v
    ok = [k for k, s in enumerate(o, 1) if value(s.split('=')[0]) == value(s.split('=')[1])]
    return ok[0] if len(ok) == 1 else None

