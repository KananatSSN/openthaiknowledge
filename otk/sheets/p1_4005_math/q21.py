"""ข้อ 21 — 53 − 42 = 11.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 53, 'steps': [('-', 42)]}
ANSWER = 11
VARIANTS = [{'start': 55}, {'steps': [('-', 43)]}, {'start': 58, 'steps': [('-', 44)]}]


def solve(start=53, steps=[('-', 42)]):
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


def check(start=53, steps=[('-', 42)]):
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
