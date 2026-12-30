"""ข้อ 24 — 40, 4040 and 404.

``check`` works with numbers only; v is the 20."""
PARAMS = {'v': 20}
ANSWER = 404
VARIANTS = [{'v': 35}]


def solve(v=20):
    return int((str(2 * v) * 2)[::-1])


def check(v=20):
    v = v + v
    v = v * 100 + v
    back = 0
    while v:
        back = 10 * back + v % 10
        v //= 10
    return back

