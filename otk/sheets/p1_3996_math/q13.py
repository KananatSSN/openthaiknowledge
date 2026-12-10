"""ข้อ 13 — 75 − 64 = 11 (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 75, 'steps': [('-', 64)]}
ANSWER = 11
VARIANTS = [{'start': 77}, {'steps': [('-', 65)]}, {'start': 80, 'steps': [('-', 66)]}]


def solve(start=75, steps=[('-', 64)]):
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


def check(start=75, steps=[('-', 64)]):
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
