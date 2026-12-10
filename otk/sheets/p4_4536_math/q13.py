"""ข้อ 13 — 14,560 shirts a day for 5 days are 72,800 (option 1); the stem's เสื้อโหล is a kind of shirt, not a dozen.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 14560, 'steps': [('*', 5)]}
ANSWER = 72800
VARIANTS = [{'start': 12500}, {'steps': [('*', 7)]}, {'start': 320, 'steps': [('*', 25)]}]


def solve(start=14560, steps=[('*', 5)]):
    v = start
    for op, x in steps:
        if op == "+":
            v += x
        elif op == "-":
            v -= x
        elif op == "*":
            v *= x
        else:
            q, r = divmod(v, x)
            if r:
                return None
            v = q
    return v


def check(start=14560, steps=[('*', 5)]):
    v = start
    for op, x in steps:
        if op in "+-":
            v = v + x if op == "+" else v - x
        elif op == "*":
            t = 0
            for _ in range(x):
                t += v
            v = t
        else:
            q = 0
            while v >= x:
                v -= x
                q += 1
            if v:
                return None
            v = q
    return v
