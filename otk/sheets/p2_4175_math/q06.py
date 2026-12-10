"""ข้อ 6 — 108 baht for 9 rulers is 12 baht each (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 108, 'steps': [('/', 9)]}
ANSWER = 12
VARIANTS = [{'start': 117}, {'steps': [('/', 12)]}, {'start': 96, 'steps': [('/', 8)]}]


def solve(start=108, steps=[('/', 9)]):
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


def check(start=108, steps=[('/', 9)]):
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
