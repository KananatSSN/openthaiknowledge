"""ข้อ 14 — ก the odd members −1 and 1 have square 1 < 4; ข 0 is even with 0 < 4.

``check`` goes through the universe."""
PARAMS = {'top': 4}
ANSWER = 'ก, ข'
VARIANTS = [{'top': 1}, {'top': 0}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(top=4):
    return _label(top > 1, top > 0)


def check(top=4):
    U = (-2, -1, 0, 1, 2)
    return _label(all(x % 2 == 0 or x * x < top for x in U), any(x % 2 == 0 and x * x < top for x in U))
