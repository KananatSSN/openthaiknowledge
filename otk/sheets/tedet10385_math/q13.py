"""ข้อ 13 — 51,562 and 51,600 baht. The answer is the option number.

``check`` computes in satang; o lists (more in A minus B)."""
PARAMS = {'o': (24, 38, -24, -38, -42)}
ANSWER = 4
VARIANTS = [{'o': (24, -38, -24, 38, -42)}]


def solve(o=(24, 38, -24, -38, -42)):
    return o.index(50000 * 1016 * 1015 // 10 ** 6 - 50000 * 1032 // 1000) + 1


def check(o=(24, 38, -24, -38, -42)):
    a = 5000000
    a += a * 16 // 1000
    a += a * 15 // 1000
    b = 5000000 + 2 * (5000000 * 16 // 1000)
    return next(k for k, v in enumerate(o, 1) if a - b == 100 * v)

