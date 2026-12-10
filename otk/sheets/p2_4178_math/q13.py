"""ข้อ 13 — 890 − 240 = 650 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 890, 'steps': [('-', 240)]}
ANSWER = 650
VARIANTS = [{'start': 900}, {'steps': [('-', 241)]}, {'start': 275, 'steps': [('-', 150)]}]


def solve(start=890, steps=[('-', 240)]):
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


def check(start=890, steps=[('-', 240)]):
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
