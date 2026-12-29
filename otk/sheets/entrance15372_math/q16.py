"""ข้อ 16 — a + b = −1 and b − a = −1, so b = −1.

``check`` tries whole a and b."""
PARAMS = {'r': (-1, 1)}
ANSWER = -1
VARIANTS = [{'r': (3, 1)}, {'r': (5, 5)}]


def solve(r=(-1, 1)):
    return (r[0] + r[1] - 2) / 2


def check(r=(-1, 1)):
    def p(x, a, b):
        return x ** 6 + a * x ** 3 - x + b
    out, = [p(0, a, b) for a in range(-30, 31) for b in range(-30, 31) if (p(1, a, b), p(-1, a, b)) == r]
    return out
