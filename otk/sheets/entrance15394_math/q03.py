"""ข้อ 3 — Both sets are the triangle (0, 0), (2, 0), (2, 4).

``check`` compares them on a grid of quarters."""
PARAMS = {'m': 2}                               # A: 0 ≤ y ≤ mx
ANSWER = '1'
VARIANTS = [{'m': 1}, {'m': 3}]


def solve(m=2):
    return '1' if m == 2 else '3' if m < 2 else '4'


def check(m=2):
    G = [(x / 4, y / 4) for x in range(-12, 13) for y in range(-12, 29)]
    A = {(x, y) for x, y in G if 0 <= x <= 2 and 0 <= y <= m * x}
    B = {(x, y) for x, y in G if 0 <= y <= 4 and y / 2 <= x <= 2}
    t = (A == B, set(G) - A == B, A < B, B < A)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
