"""ข้อ 9 — 856 − 192 = 664 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 856, 'steps': [('-', 192)]}
ANSWER = 664
VARIANTS = [{'start': 900}, {'steps': [('-', 193)]}, {'start': 450, 'steps': [('-', 275)]}]


def solve(start=856, steps=[('-', 192)]):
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


def check(start=856, steps=[('-', 192)]):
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
