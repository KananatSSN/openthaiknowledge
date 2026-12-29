"""ข้อ 26 — y ≥ |x| inside the circle of radius √2: the upper quarter only.

``check`` compares the pictures on a grid."""
PARAMS = {'rule': 'y >= |x|'}
ANSWER = '4'
VARIANTS = [{'rule': '|y| >= |x|'}, {'rule': 'y >= x'}]


def solve(rule='y >= |x|'):
    return {'y >= |x|': '4', '|y| >= |x|': '3', 'y >= x': '2'}[rule]


def check(rule='y >= |x|'):
    G = [(x / 8, y / 8) for x in range(-12, 13) for y in range(-12, 13) if x * x + y * y <= 128]
    f = {'y >= |x|': lambda x, y: y >= (x * x) ** 0.5, '|y| >= |x|': lambda x, y: y * y >= x * x, 'y >= x': lambda x, y: y >= x}[rule]
    S = [p for p in G if f(*p)]
    t = (lambda x, y: y <= x, lambda x, y: y >= x, lambda x, y: y >= max(x, -x) or y <= min(x, -x), lambda x, y: y >= max(x, -x))
    return ', '.join(str(i) for i, g in enumerate(t, 1) if [p for p in G if g(*p)] == S) or '5'
