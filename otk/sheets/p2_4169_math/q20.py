"""ข้อ 20 — 4 periods of 20 minutes = 80 minutes (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 4, 'steps': [('*', 20)]}
ANSWER = 80
VARIANTS = [{'start': 5}, {'steps': [('*', 21)]}, {'start': 3, 'steps': [('*', 45)]}]


def solve(start=4, steps=[('*', 20)]):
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


def check(start=4, steps=[('*', 20)]):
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
