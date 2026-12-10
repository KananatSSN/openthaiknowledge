"""ข้อ 1 — 28 fish at 4 a jar need 7 jars (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 28, 'steps': [('/', 4)]}
ANSWER = 7
VARIANTS = [{'start': 32}, {'steps': [('/', 7)]}, {'start': 45, 'steps': [('/', 9)]}]


def solve(start=28, steps=[('/', 4)]):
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


def check(start=28, steps=[('/', 4)]):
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
