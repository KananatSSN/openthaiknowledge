"""ข้อ 15 — 3,852 bottles in boxes of 4 fill 963 boxes (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 3852, 'steps': [('/', 4)]}
ANSWER = 963
VARIANTS = [{'start': 4000}, {'steps': [('/', 6)]}, {'start': 1236, 'steps': [('/', 3)]}]


def solve(start=3852, steps=[('/', 4)]):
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


def check(start=3852, steps=[('/', 4)]):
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
