"""ข้อ 16 — s = x + y and p = xy satisfy s + p = 47 and sp = 462, so {s, p} = {14, 33}; only s = 14, p = 33 gives integers (11, 3):
x² − y² = 112.

The answer is x² − y². ``check`` tries every pair."""

PARAMS = {'s1': 47, 's2': 462}
ANSWER = 112
VARIANTS = [{'s1': 23, 's2': 120}, {'s1': 29, 's2': 180}, {'s1': 19, 's2': 84}]


def solve(s1=47, s2=462):
    import math
    out = set()
    for s in range(1, s1):
        p = s1 - s
        if s * p == s2:
            d = s * s - 4 * p
            r = math.isqrt(d) if d >= 0 else -1
            if r >= 0 and r * r == d and (s + r) % 2 == 0:
                x, y = (s + r) // 2, (s - r) // 2
                if y > 0 and x > y:
                    out.add(x * x - y * y)
    assert len(out) == 1
    return out.pop()


def check(s1=47, s2=462):
    out = {x * x - y * y for x in range(1, 100) for y in range(1, x) if x * y + x + y == s1 and x * x * y + x * y * y == s2}
    assert len(out) == 1
    return out.pop()
