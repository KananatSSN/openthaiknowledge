"""ข้อ 32 — z = (a + bi)(a + ci)/(2a + (b + c)i), and |z|² is the quotient of the squares.

``check`` compares the options for several numbers."""
PARAMS = {'s': 1}                               # 1/(a + bi) + s/(a + ci)
ANSWER = '1'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '1' if s == 1 else 'ไม่มี'


def check(s=1):
    ok = {'1', '2', '3', '4'}
    for a, b, c in ((1, 2, 5), (3, -1, 2), (2, 1, 4)):
        z = 1 / (1 / complex(a, b) + s / complex(a, c))
        A, B, C = a * a, b * b, c * c
        o = ((A + B) * (A + C) / (4 * A + (b + c) ** 2), (A + B) * (A + C) / (4 * A + B + C),
             (A - B) * (A - C) / (4 * A - (b + c) ** 2) if 4 * A != (b + c) ** 2 else None,
             (A - B) * (A - C) / (4 * A - B - C) if 4 * A != B + C else None)
        for i, v in enumerate(o, 1):
            if v is None or abs(v - z.real ** 2 - z.imag ** 2) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or 'ไม่มี'
