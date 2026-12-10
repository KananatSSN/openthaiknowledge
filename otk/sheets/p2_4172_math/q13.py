"""ข้อ 13 — 650 − 430 = 220 baht more (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 650, 'steps': [('-', 430)]}
ANSWER = 220
VARIANTS = [{'start': 687}, {'steps': [('-', 441)]}, {'start': 750, 'steps': [('-', 421)]}]


def solve(start=650, steps=[('-', 430)]):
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


def check(start=650, steps=[('-', 430)]):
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
