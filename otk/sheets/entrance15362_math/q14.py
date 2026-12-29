"""ข้อ 14 — ก with t = √x, y = 4 needs t⁴ − 4t + 4 = 0, whose least value is 1; ข the range of r⁻¹ is the domain of r, x ≥ 0 without 4.

``check`` scans y over the domain."""
PARAMS = {'v': 4, 'hole': True}
ANSWER = 'ข'
VARIANTS = [{'v': 2}, {'hole': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(v=4, hole=True):
    # y = v:  t⁴ − vt + 2v − 4 = 0 with t ≥ 0; least at t = ∛(v/4)
    t = (v / 4) ** (1 / 3)
    return _label(t ** 4 - v * t + 2 * v - 4 <= 0, hole)


def check(v=4, hole=True):
    def y(x):
        return (x * x - 4) / (x ** 0.5 - 2)
    low = [y(i / 1000) - v for i in range(4000)]
    high = [y(4 + i / 1000) - v for i in range(1, 9000)]
    hit = any(d == 0 for d in low + high) or any(p * q < 0 for side in (low, high) for p, q in zip(side, side[1:]))
    try:
        y(4)
        fails = False
    except ZeroDivisionError:
        fails = True
    return _label(hit, fails == hole)
