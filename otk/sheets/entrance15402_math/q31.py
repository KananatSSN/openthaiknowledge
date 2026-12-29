"""ข้อ 31 — The determinant 2t + s must not be 0.

``check`` eliminates x: (s + 2t)y = c + 2k has one root for every c, k only when s + 2t ≠ 0."""
PARAMS = {'a': -1}                              # ax + ty = k
ANSWER = '3'
VARIANTS = [{'a': 1}]


def solve(a=-1):
    return '3' if a == -1 else '2'              # 2t − as ≠ 0


def check(a=-1):
    R = [v for v in range(-4, 5) if v]
    good = {(s, t) for s in R for t in R if all(sum(2 * x + s * y == 0 == a * x + t * y for y in range(-8, 9)) <= 1 for x in range(-8, 9))
            and not any(2 * x + s * y == 0 == a * x + t * y for x in range(-8, 9) for y in range(-8, 9) if x or y)}
    t = (lambda s, t: s == 2 * t, lambda s, t: s != 2 * t, lambda s, t: s != -2 * t, lambda s, t: s == -2 * t)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if {(p, q) for p in R for q in R if f(p, q)} == good) or '5'
