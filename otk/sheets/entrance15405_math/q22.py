"""ข้อ 22 — A is x ≤ 3 and B leaves out −2 and −4, where |x + 3| = 1.

``check`` compares the pictures on quarters."""
PARAMS = {'root': True}                         # y = √(3 − x), or y = 1/√(3 − x)
ANSWER = '3'
VARIANTS = [{'root': False}]


def solve(root=True):
    return '3' if root else '1'


def check(root=True):
    G = [k / 4 for k in range(-40, 41)]
    S = [x for x in G if (x <= 3 if root else x < 3) and 1 - abs(x + 3) != 0]
    t = (lambda x: x < 3 and x not in (-4, -2), lambda x: x != 3, lambda x: x <= 3 and x not in (-4, -2), lambda x: x < 3 and x != -2)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if [x for x in G if f(x)] == S) or '5'
