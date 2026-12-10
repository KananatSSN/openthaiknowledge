"""ข้อ 14 — half a dozen (6) cartons for 30 baht is 5 baht each (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 30, 'steps': [('/', 6)]}
ANSWER = 5
VARIANTS = [{'start': 42}, {'steps': [('/', 3)]}, {'start': 96, 'steps': [('/', 12)]}]


def solve(start=30, steps=[('/', 6)]):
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


def check(start=30, steps=[('/', 6)]):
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
