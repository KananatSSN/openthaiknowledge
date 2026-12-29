"""ข้อ 21 — x² + (7 − x)² < 25 gives 3 < x < 4, and the shorter side is below 3.5.

``check`` tests many lengths."""
PARAMS = {'side': 'shorter'}
ANSWER = '4'
VARIANTS = [{'side': 'any'}]


def solve(side='shorter'):
    return '4' if side == 'shorter' else '1'


def check(side='shorter'):
    G = [k / 100 for k in range(1, 700)]
    X = [x for x in G if (x * x + (7 - x) ** 2) < 25 and (side == 'any' or x < 7 - x)]
    t = (lambda x: 3 < x < 4, lambda x: 0 < x < 12 / 7, lambda x: x == 3, lambda x: 3 < x < 3.5)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if [x for x in G if f(x)] == X) or '5'
