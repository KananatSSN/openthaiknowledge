"""ข้อ 13 — 285 − 120 = 165 cm left (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 285, 'steps': [('-', 120)]}
ANSWER = 165
VARIANTS = [{'start': 300}, {'steps': [('-', 121)]}, {'start': 95, 'steps': [('-', 37)]}]


def solve(start=285, steps=[('-', 120)]):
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


def check(start=285, steps=[('-', 120)]):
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
