"""ข้อ 27 — both are least at x = −1, where the sum is 0 + 2.

``check`` scans the values."""
PARAMS = {'c': 1, 'low': 2}
ANSWER = 'ก, ข'
VARIANTS = [{'c': 3, 'low': 2}, {'low': 0}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(c=1, low=2):
    # f = 2|x + c|; between −c and −1 the sum has slope 2 or −2 against 2(x + 1)
    if c == 1:
        return _label(True, low == 2)
    x = -1 - (1 if c > 1 else -1)       # slope 2(x + 1) ± 2 = 0
    x = max(x, -c) if c > 1 else min(x, -c)
    return _label(False, 2 * abs(x + c) + x * x + 2 * x + 3 == low)


def check(c=1, low=2):
    xs = [i / 8 for i in range(-80, 81)]
    f, g = [2 * abs(x + c) for x in xs], [x * x + 2 * x + 3 for x in xs]
    return _label(xs[f.index(min(f))] == xs[g.index(min(g))], min(p + q for p, q in zip(f, g)) == low)
