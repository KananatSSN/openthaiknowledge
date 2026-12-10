"""ข้อ 7 — 1,800 baht for 9 shirts is 200 baht each (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1800, 'steps': [('/', 9)]}
ANSWER = 200
VARIANTS = [{'start': 2250}, {'steps': [('/', 5)]}, {'start': 960, 'steps': [('/', 8)]}]


def solve(start=1800, steps=[('/', 9)]):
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


def check(start=1800, steps=[('/', 9)]):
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
