"""ข้อ 24 — conjugates are roots too: (x² − 2x + 2)(x² − 4x + 5) has x-coefficient −18 and constant 10.

``check`` solves for a and b from f(1 + i) = 0 and tests the other root."""
PARAMS = {'p': 1, 'q': 2}
ANSWER = -8
VARIANTS = [{'q': 3}, {'p': -1}]


def solve(p=1, q=2):
    c, d = p * p + 1, q * q + 1
    return -2 * p * d - 2 * q * c + c * d


def check(p=1, q=2):
    # x³ and x² coefficients from the roots, then a and b from one complex equation
    s3 = -2 * (p + q)
    s2 = p * p + 1 + q * q + 1 + 4 * p * q
    z = complex(p, 1)
    rest = z ** 4 + s3 * z ** 3 + s2 * z * z
    a = -rest.imag
    b = -(rest.real + a * p)
    w = complex(q, 1)
    assert abs(w ** 4 + s3 * w ** 3 + s2 * w * w + a * w + b) < 1e-9
    return a + b
