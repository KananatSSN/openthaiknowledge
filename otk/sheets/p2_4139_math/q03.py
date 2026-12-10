"""ข้อ 3 — 15 kg at 3 kg a day lasts 5 days (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 15, 'steps': [('/', 3)]}
ANSWER = 5
VARIANTS = [{'start': 21}, {'steps': [('/', 5)]}, {'start': 28, 'steps': [('/', 4)]}]


def solve(start=15, steps=[('/', 3)]):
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


def check(start=15, steps=[('/', 3)]):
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
