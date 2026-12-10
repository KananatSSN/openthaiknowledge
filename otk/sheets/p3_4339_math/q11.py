"""ข้อ 11 — 15 crates of 30 boxes are 450 boxes (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 15, 'steps': [('*', 30)]}
ANSWER = 450
VARIANTS = [{'start': 12}, {'steps': [('*', 24)]}, {'start': 7, 'steps': [('*', 48)]}]


def solve(start=15, steps=[('*', 30)]):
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


def check(start=15, steps=[('*', 30)]):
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
