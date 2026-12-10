"""ข้อ 7 — 60 = 0.04x + 28 gives x = 800 m.

The answer is the depth. ``check`` goes down 50 m at a time."""

PARAMS = {'rise': 2, 'per': 50, 'top': 28, 'temp': 60}
ANSWER = 800
VARIANTS = [{'temp': 40}, {'per': 100}, {'temp': 100, 'rise': 3, 'top': 25}]


def solve(rise=2, per=50, top=28, temp=60):
    v = (temp - top) * per / rise
    return int(v) if v == int(v) else v


def check(rise=2, per=50, top=28, temp=60):
    x, t = 0, top
    while t < temp:
        x += per
        t += rise
    return x if t == temp else None
