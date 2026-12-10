"""ข้อ 16 — 1,455 fish in bags of 5 fill 291 bags (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1455, 'steps': [('/', 5)]}
ANSWER = 291
VARIANTS = [{'start': 2000}, {'steps': [('/', 3)]}, {'start': 810, 'steps': [('/', 6)]}]


def solve(start=1455, steps=[('/', 5)]):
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


def check(start=1455, steps=[('/', 5)]):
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
