"""ข้อ 8 — 865 − 472 = 393 more chickens (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 865, 'steps': [('-', 472)]}
ANSWER = 393
VARIANTS = [{'start': 900}, {'steps': [('-', 473)]}, {'start': 312, 'steps': [('-', 158)]}]


def solve(start=865, steps=[('-', 472)]):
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


def check(start=865, steps=[('-', 472)]):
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
