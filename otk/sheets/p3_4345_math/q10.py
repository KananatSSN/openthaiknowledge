"""ข้อ 10 — 320 cakes in boxes of 4 fill 80 boxes (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 320, 'steps': [('/', 4)]}
ANSWER = 80
VARIANTS = [{'start': 480}, {'steps': [('/', 8)]}, {'start': 225, 'steps': [('/', 5)]}]


def solve(start=320, steps=[('/', 4)]):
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


def check(start=320, steps=[('/', 4)]):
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
