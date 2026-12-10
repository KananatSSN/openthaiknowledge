"""ข้อ 15 — 1,250 sweets among 50 pupils is 25 each (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1250, 'steps': [('/', 50)]}
ANSWER = 25
VARIANTS = [{'start': 1500}, {'steps': [('/', 25)]}, {'start': 630, 'steps': [('/', 18)]}]


def solve(start=1250, steps=[('/', 50)]):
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


def check(start=1250, steps=[('/', 50)]):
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
