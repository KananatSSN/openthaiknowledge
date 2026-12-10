"""ข้อ 6 — 395 − 43 = 352 cartons (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 395, 'steps': [('-', 43)]}
ANSWER = 352
VARIANTS = [{'start': 420}, {'steps': [('-', 44)]}, {'start': 210, 'steps': [('-', 95)]}]


def solve(start=395, steps=[('-', 43)]):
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


def check(start=395, steps=[('-', 43)]):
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
