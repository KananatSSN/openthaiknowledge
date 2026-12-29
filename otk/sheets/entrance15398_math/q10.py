"""ข้อ 10 — (x + 2)² − (2x + 3) = (x + 1)²; with t = ⁵√(x + 1), t² − 2t = 3, t = 3 or −1: x = 242 or −2.

``check`` finds the solutions by bisection."""
PARAMS = {'c': 3}                               # the right-hand side
ANSWER = '1'
VARIANTS = [{'c': 8}]
_O = ((-10, 300), (400, 600), (-64, -32), (250, 350))


def _pick(r):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if r and all(a <= x <= b for x in r)) or 'ไม่มี'


def solve(c=3):
    d = (1 + c) ** 0.5
    return _pick([(1 + d) ** 5 - 1, (1 - d) ** 5 - 1])


def check(c=3):
    def root(t):
        return t ** 0.2 if t >= 0 else -(-t) ** 0.2

    def g(x):
        return root((x + 2) ** 2 - (2 * x + 3)) - 2 * root(x + 1) - c
    r = []
    for k in range(-200, 3000):
        a, b = (k + 0.3) / 2, (k + 1.3) / 2
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)
            r.append(a)
    return _pick(r) if len(r) == 2 else None
