"""ข้อ 4 — (−2) · 3 · (−5).

``check`` steps down to the integers; t is the −1.2 in tenths."""
PARAMS = {'t': -12}
ANSWER = 30
VARIANTS = [{'t': -21}]


def solve(t=-12):
    return (t // 10) * 3 * -5


def check(t=-12):
    p = 1
    for v in (t, 34, -50):
        n = 100
        while 10 * n > v:
            n -= 1
        p *= n
    return p

