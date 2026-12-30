"""ข้อ 14 — 4(a² − b²)³ = 2⁵ · 9⁶, so a² − b² = 2 · 81.

``check`` puts in concrete numbers; e is the exponent 6 of 9."""
PARAMS = {'e': 6}
ANSWER = 162
VARIANTS = [{'e': 3}]


def solve(e=6):
    return 2 * 9 ** (e // 3)


def check(e=6):
    for d in range(1, 2000):                 # a + b = d, a - b = 1
        u, v = d ** 3, 1
        if (u + v) ** 2 - (u - v) ** 2 == 2 ** 5 * 9 ** e:
            return d
    return None

