"""ข้อ 15 — z̄ − i is the conjugate of z + i, so |z + i|² = 1: a circle with the centre −i.

The curve is ``p``·ww̄ + ``s``·(w² + w̄²) + ``t``·(w + w̄) = 1 with w = z + i; the printed one has p = 1. ``check`` finds the square terms from
second differences."""
PARAMS = {'p': 1, 's': 0, 't': 0}
ANSWER = 'วงกลม'
VARIANTS = [{'p': 0, 's': 1}, {'p': 3, 's': 1}, {'p': 0, 't': 1}]


def solve(p, s, t):
    # with w = u + iv: (p + 2s)u² + (p − 2s)v² + 2tu = 1
    if p == s == 0:
        return 'เส้นตรง'
    if s == 0:
        return 'วงกลม'
    return 'วงรี' if abs(p) > abs(2 * s) else 'ไฮเพอร์โบลา'


def check(p, s, t):
    def F(x, y):
        z = complex(x, y)
        w, v = z + 1j, z.conjugate() - 1j
        return (p * w * v + s * (w * w + v * v) + t * (w + v)).real - 1
    A = (F(1, 0) - 2 * F(0, 0) + F(-1, 0)) / 2
    C = (F(0, 1) - 2 * F(0, 0) + F(0, -1)) / 2
    B = F(1, 1) - F(1, 0) - F(0, 1) + F(0, 0)
    if abs(A) + abs(B) + abs(C) < 1e-9:
        return 'เส้นตรง'
    if abs(A - C) + abs(B) < 1e-9:
        return 'วงกลม'
    return 'วงรี' if 4 * A * C - B * B > 0 else 'ไฮเพอร์โบลา'
