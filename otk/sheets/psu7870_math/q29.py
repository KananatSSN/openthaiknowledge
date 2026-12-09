"""ข้อ 29 — c² − b² = 289 = 1 · 289 gives c = 145, b = 144: perimeter 17 + 144 + 145 = 306.

The answer is the perimeter (a tuple if several). ``solve`` factors a²; ``check`` searches c."""

PARAMS = {'a': 17}
ANSWER = 306
VARIANTS = [{'a': 13}, {'a': 11}, {'a': 12}]


def solve(a=17):
    out = []
    N = a * a
    for d in range(1, a):
        if N % d == 0 and (N // d - d) % 2 == 0:
            e = N // d
            out.append(a + (e - d) // 2 + (e + d) // 2)
    out = sorted(set(out))
    return out[0] if len(out) == 1 else tuple(out)


def check(a=17):
    import math
    out = []
    for c in range(a + 1, a * a + 1):
        b2 = c * c - a * a
        b = math.isqrt(b2)
        if b > 0 and b * b == b2:
            out.append(a + b + c)
    out = sorted(set(out))
    return out[0] if len(out) == 1 else tuple(out)
