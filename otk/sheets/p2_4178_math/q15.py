"""ข้อ 15 — 366 − 123 = 243 days left (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 366, 'steps': [('-', 123)]}
ANSWER = 243
VARIANTS = [{'start': 365}, {'steps': [('-', 124)]}, {'start': 365, 'steps': [('-', 300)]}]


def solve(start=366, steps=[('-', 123)]):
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


def check(start=366, steps=[('-', 123)]):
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
