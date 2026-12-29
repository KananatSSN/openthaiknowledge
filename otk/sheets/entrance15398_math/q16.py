"""ข้อ 16 — In 2, v = −u, so only multiples of u can be written.

``check`` tests several a and b."""
PARAMS = {'s': -1}                              # statement 2: v = s·ai + bj
ANSWER = '2'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '2' if s == -1 else 'ไม่มี'


def check(s=-1):
    P = [(a, b) for a in (-3, 1, 2) for b in (-2, 1, 5)]

    def spans(u, v):                            # (1, 0) and (0, 1) can both be written with u and v
        d = u[0] * v[1] - u[1] * v[0]
        if d == 0:
            return False
        x, y = v[1] / d, -u[1] / d
        return abs(x * u[0] + y * v[0] - 1) < 1e-9 and abs(x * u[1] + y * v[1]) < 1e-9
    one = all((a + a) * (a - a) + (b - b) * (b + b) == 0 for a, b in P)
    two = all(spans((a, -b), (s * a, b)) for a, b in P)
    R = range(-4, 5)
    three = all([(x, y) for x in R for y in R if x * a + y * a == 0 and x * b - y * b == 0] == [(0, 0)] for a, b in P)
    four = all((a + b) ** 2 + (a - b) ** 2 == 2 * (a * a + b * b) for a, b in P)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
