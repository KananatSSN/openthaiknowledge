"""ข้อ 12 — 600 − 150 = 450 baht at first (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 600, 'steps': [('-', 150)]}
ANSWER = 450
VARIANTS = [{'start': 750}, {'steps': [('-', 275)]}, {'start': 95, 'steps': [('-', 38)]}]


def solve(start=600, steps=[('-', 150)]):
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


def check(start=600, steps=[('-', 150)]):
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
