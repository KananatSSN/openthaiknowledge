"""ข้อ 11 — 24 boxes of 10 are 240 pieces (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 24, 'steps': [('*', 10)]}
ANSWER = 240
VARIANTS = [{'start': 36}, {'steps': [('*', 12)]}, {'start': 15, 'steps': [('*', 8)]}]


def solve(start=24, steps=[('*', 10)]):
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


def check(start=24, steps=[('*', 10)]):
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
