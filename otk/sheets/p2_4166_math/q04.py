"""ข้อ 4 — 35 flowers at 5 a vase fill 7 vases (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 35, 'steps': [('/', 5)]}
ANSWER = 7
VARIANTS = [{'start': 45}, {'steps': [('/', 7)]}, {'start': 28, 'steps': [('/', 4)]}]


def solve(start=35, steps=[('/', 5)]):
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


def check(start=35, steps=[('/', 5)]):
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
