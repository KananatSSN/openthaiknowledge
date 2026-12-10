"""ข้อ 3 — 6 bottles at 1,560 baht cost 9,360 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1560, 'steps': [('*', 6)]}
ANSWER = 9360
VARIANTS = [{'start': 1750}, {'steps': [('*', 4)]}, {'start': 345, 'steps': [('*', 7)]}]


def solve(start=1560, steps=[('*', 6)]):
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


def check(start=1560, steps=[('*', 6)]):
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
