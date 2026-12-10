"""ข้อ 14 — 12,500 ml in 50-ml bottles fill 250 bottles (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12500, 'steps': [('/', 50)]}
ANSWER = 250
VARIANTS = [{'start': 15000}, {'steps': [('/', 25)]}, {'start': 4800, 'steps': [('/', 40)]}]


def solve(start=12500, steps=[('/', 50)]):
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


def check(start=12500, steps=[('/', 50)]):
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
