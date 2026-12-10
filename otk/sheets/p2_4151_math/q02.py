"""ข้อ 2 — 40 pupils in groups of 8 make 5 groups (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 40, 'steps': [('/', 8)]}
ANSWER = 5
VARIANTS = [{'start': 48}, {'steps': [('/', 4)]}, {'start': 36, 'steps': [('/', 6)]}]


def solve(start=40, steps=[('/', 8)]):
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


def check(start=40, steps=[('/', 8)]):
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
