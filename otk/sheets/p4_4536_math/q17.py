"""ข้อ 17 — 82,250 jars in boxes of 25 fill 3,290 boxes (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 82250, 'steps': [('/', 25)]}
ANSWER = 3290
VARIANTS = [{'start': 90000}, {'steps': [('/', 50)]}, {'start': 3600, 'steps': [('/', 48)]}]


def solve(start=82250, steps=[('/', 25)]):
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


def check(start=82250, steps=[('/', 25)]):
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
