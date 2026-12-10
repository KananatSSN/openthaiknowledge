"""ข้อ 8 — 84,750 − 59,644 = 25,106 books (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 84750, 'steps': [('-', 59644)]}
ANSWER = 25106
VARIANTS = [{'start': 90000}, {'steps': [('-', 45678)]}, {'start': 1500, 'steps': [('-', 999)]}]


def solve(start=84750, steps=[('-', 59644)]):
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


def check(start=84750, steps=[('-', 59644)]):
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
