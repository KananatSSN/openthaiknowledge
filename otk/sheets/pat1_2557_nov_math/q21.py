"""ข้อ 21 — ก: d > b gives a = 24/b > 24/d = 3c, so √a(a + 1)ᵈ > √c(c + 1)ᵇ and the sign is the other way. ข: a < c gives
b > 3d, so 0.01ᵇ < 0.01³ᵈ < 0.05ᵈ. Only ข.

``sign`` is the one in ก and ``base`` the 0.05. ``check`` tests a grid of values of b and d."""
import math

PARAMS = {'sign': '<', 'base': 0.05}
ANSWER = 'ข'
VARIANTS = [{'sign': '>'}, {'base': 1e-7}, {'sign': '>', 'base': 1e-7}]


def solve(sign, base):
    return ('ก' if sign == '>' else '') + ('ข' if 0.01 ** 3 <= base else '') or 'ไม่มี'


def check(sign, base):
    first = second = True
    values = [0.05 * 1.07 ** k for k in range(100)]
    for b in values:
        for d in values:
            a, c = 24 / b, 8 / d
            if d > b:                                    # logarithms of the two sides
                left = math.log(a) / 2 - b * math.log(c + 1)
                right = math.log(c) / 2 - d * math.log(a + 1)
                first &= left < right if sign == '<' else left > right
            if a < c:
                second &= b * math.log(0.01) < d * math.log(base)
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
