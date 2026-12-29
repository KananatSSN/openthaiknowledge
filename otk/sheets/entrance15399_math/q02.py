"""ข้อ 2 — The parabola y = x² − 3 and the line y = (x − 3)/2 meet at (−1, −2) and (3/2, −3/4), the highest point between them.

``check`` compares each point with its set on a grid of eighths."""
PARAMS = {'c': 3}                               # A: y < x² − c
ANSWER = '3'
VARIANTS = [{'c': 2}]


def solve(c=3):
    x = (1 + (1 + 8 * (2 * c - 3)) ** 0.5) / 4  # 2x² − x − (2c − 3) = 0
    return '3' if abs(x - 1.5) < 1e-9 else 'ไม่มี'


def check(c=3):
    def a(x, y):
        return y < x * x - c

    def b(x, y):
        return 2 * y + 3 * (x + 1) > 4 * x
    G = [(j / 8, k / 8) for j in range(-24, 25) for k in range(-32, 49)]
    both, less = [p for p in G if not a(*p) and b(*p)], [p for p in G if not a(*p) and not b(*p)]
    P, Q = (-1, -2), (1.5, -0.75)
    t = ((P, both, max), (Q, both, min), (Q, less, max), (P, less, min))
    return ', '.join(str(i) for i, (p, s, best) in enumerate(t, 1) if p in s and p[1] == best(y for x, y in s)) or 'ไม่มี'
