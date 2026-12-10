"""ข้อ 11 — 52 − 20 = 32 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 52, 'steps': [('-', 20)]}
ANSWER = 32
VARIANTS = [{'start': 54}, {'steps': [('-', 21)]}, {'start': 57, 'steps': [('-', 22)]}]


def solve(start=52, steps=[('-', 20)]):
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


def check(start=52, steps=[('-', 20)]):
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
