"""ข้อ 10 — 12,090 − 3,574 = 8,516 good mangosteens (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12090, 'steps': [('-', 3574)]}
ANSWER = 8516
VARIANTS = [{'start': 15000}, {'steps': [('-', 4321)]}, {'start': 1000, 'steps': [('-', 128)]}]


def solve(start=12090, steps=[('-', 3574)]):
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


def check(start=12090, steps=[('-', 3574)]):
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
