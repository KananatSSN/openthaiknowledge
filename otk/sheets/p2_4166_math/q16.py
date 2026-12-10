"""ข้อ 16 — 175 − 75 = 100 kg left (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 175, 'steps': [('-', 75)]}
ANSWER = 100
VARIANTS = [{'start': 200}, {'steps': [('-', 76)]}, {'start': 63, 'steps': [('-', 28)]}]


def solve(start=175, steps=[('-', 75)]):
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


def check(start=175, steps=[('-', 75)]):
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
