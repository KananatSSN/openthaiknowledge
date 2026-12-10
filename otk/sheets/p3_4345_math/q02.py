"""ข้อ 2 — 2,490 baht a month for 8 months is 19,920 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2490, 'steps': [('*', 8)]}
ANSWER = 19920
VARIANTS = [{'start': 2650}, {'steps': [('*', 6)]}, {'start': 999, 'steps': [('*', 9)]}]


def solve(start=2490, steps=[('*', 8)]):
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


def check(start=2490, steps=[('*', 8)]):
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
