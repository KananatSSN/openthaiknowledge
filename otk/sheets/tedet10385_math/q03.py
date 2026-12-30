"""ข้อ 3 — n > 0 and mn < 0. The answer is the option number.

``check`` draws lines for whole m and n; o lists the signs of m and n in the options."""
PARAMS = {'o': ((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 1))}
ANSWER = 3
VARIANTS = [{'o': ((1, 1), (-1, 1), (1, -1), (-1, -1), (0, 1))}]


def solve(o=((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 1))):
    return o.index((-1, 1)) + 1


def check(o=((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 1))):
    sign = lambda v: (v > 0) - (v < 0)
    seen = {(sign(m), sign(n)) for m in range(-4, 5) for n in range(-4, 5) if m * n * 0 + n > 0 and m * n * 1 + n < m * n * 0 + n}
    return o.index(seen.pop()) + 1 if len(seen) == 1 else None

