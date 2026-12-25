"""ข้อ 16 — with y = 0, f(t) = t − f(0) − 4, and t = 0 gives f(0) = −2: f(10) = 8.

4 is ``k``. ``check`` tries each f(0) and tests the rule."""
PARAMS = {'k': 4}
ANSWER = 8
VARIANTS = [{'k': 0}, {'k': -6}, {'k': 10}]


def solve(k):
    return 10 - k // 2


def check(k):
    out = []
    for c in range(-30, 31):                              # c = f(0) fixes f
        f = lambda t: t - c - k
        if f(0) == c and all(f(x + f(y)) == x + y - k for x in range(-9, 10) for y in range(-9, 10)):
            out.append(f(10))
    return out[0] if len(out) == 1 else None
