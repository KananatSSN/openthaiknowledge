"""ข้อ 23 — f′ = (8/3)x^(−1/3)(x² − 4): positive on (−2, 0) and (2, ∞).

``check`` compares values of f in small steps."""
PARAMS = {'c': 16}
ANSWER = '2'
VARIANTS = [{'c': -16}]


def _root(x):
    return abs(x) ** (2 / 3)


def solve(c=16):
    return '2' if c == 16 else 'ไม่มี'          # c = −16 rises on all of (0, ∞)


def check(c=16):
    def f(x):
        return _root(x) * (x * x - c)
    xs = [k / 8 for k in range(-64, 64)]
    up = {x for x in xs if f(x + 0.125) > f(x)}
    said = ({x for x in xs if x < -2 or 0 <= x < 2}, {x for x in xs if -2 <= x < 0 or x >= 2}, {x for x in xs if x < -2}, {x for x in xs if x >= 2})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == up) or 'ไม่มี'
