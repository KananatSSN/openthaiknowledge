"""ข้อ 97 — Centre (4, 2), a = 3, b = 2: 4(x − 4)² + 9(y − 2)² = 36.

``check`` recovers the coefficients from values of the left side and tests four points; b is the half minor axis."""
PARAMS = {'b': 2}
ANSWER = '4x² + 9y² − 32x − 36y + 64 = 0'
VARIANTS = [{'b': 4}]


def solve(b=2):
    q = b * b
    return f'{q}x² + 9y² − {8 * q}x − 36y + {16 * q + 36 - 9 * q} = 0'


def check(b=2):
    def F(x, y):
        return b * b * (x - 4) ** 2 + 9 * (y - 2) ** 2 - 9 * b * b
    assert all(F(x, y) == 0 for x, y in ((1, 2), (7, 2), (4, 2 + b), (4, 2 - b)))
    f = F(0, 0)
    a, c = (F(1, 0) + F(-1, 0)) // 2 - f, (F(0, 1) + F(0, -1)) // 2 - f
    d, e = (F(1, 0) - F(-1, 0)) // 2, (F(0, 1) - F(0, -1)) // 2
    assert d < 0 and e < 0 and f > 0
    return f'{a}x² + {c}y² − {-d}x − {-e}y + {f} = 0'
