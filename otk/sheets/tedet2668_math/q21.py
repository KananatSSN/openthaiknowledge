"""ข้อ 21 — 43 + 4 + (74 − 36).

``check`` counts the big and small pictures; f lists both for the five towns."""
PARAMS = {'f': ((3, 1), (4, 3), (2, 0), (0, 4), (1, 2))}
ANSWER = 85
VARIANTS = [{'f': ((3, 1), (4, 1), (2, 0), (0, 4), (1, 2))}]


def solve(f=((3, 1), (4, 3), (2, 0), (0, 4), (1, 2))):
    a, b, c, d, e = (10 * x + y for x, y in f)
    assert b == max(a, b, c, d, e) and d == min(a, b, c, d, e)
    return b + d + (a + b) - (c + d + e)


def check(f=((3, 1), (4, 3), (2, 0), (0, 4), (1, 2))):
    n = [sum([10] * x + [1] * y) for x, y in f]
    upper = lower = 0
    for k, v in enumerate(n):
        if k < 2:
            upper += v
        else:
            lower += v
    return max(n) + min(n) + upper - lower

