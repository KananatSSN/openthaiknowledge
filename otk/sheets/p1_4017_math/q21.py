"""ข้อ 21 — 55 − 39 = 16.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 55, 'steps': [('-', 39)]}
ANSWER = 16
VARIANTS = [{'start': 57}, {'steps': [('-', 40)]}, {'start': 60, 'steps': [('-', 41)]}]


def solve(start=55, steps=[('-', 39)]):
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


def check(start=55, steps=[('-', 39)]):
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
