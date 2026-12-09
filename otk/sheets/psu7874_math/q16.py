"""ข้อ 16 — the left side is sin 8x/(sin x cos x) = 2 sin 8x/sin 2x; sin 8x = 4 sin 2x cos 2x cos 4x; and 2 cos 2x cos 4x =
cos 2x + cos 6x: a = 2, b = 8, c = 4, total 14.

The answer is a + b + c. The left side is k(sin nx/sin x + s·cos nx/cos x), which is 2k sin((n + s)x)/sin 2x; the printed shape
needs n + s = 8. ``solve`` uses the identities; ``check`` divides numerically at two sample points."""

PARAMS = {'n': 7, 's': 1, 'k': 1}
ANSWER = 14
VARIANTS = [{'k': 2}, {'n': 9, 's': -1}, {'n': 9, 's': -1, 'k': 3}]


def solve(n=7, s=1, k=1):
    assert n + s == 8
    a = 2 * k                                       # 2k sin 8x / sin 2x
    b = a * 4                                       # sin 8x = 4 sin 2x cos 2x cos 4x
    c = b // 2                                      # 2 cos 2x cos 4x = cos 2x + cos 6x
    return a + b + c


def check(n=7, s=1, k=1):
    import math
    L = lambda x: k * (math.sin(n * x) / math.sin(x) + s * math.cos(n * x) / math.cos(x))
    out = []
    for x in (0.3713, 1.1291):
        a = L(x) * math.sin(2 * x) / math.sin(8 * x)
        b = L(x) / (math.cos(2 * x) * math.cos(4 * x))
        c = L(x) / (math.cos(2 * x) + math.cos(6 * x))
        out.append((a, b, c))
    assert all(abs(u - v) < 1e-9 for u, v in zip(*out))
    return int(round(sum(out[0])))
