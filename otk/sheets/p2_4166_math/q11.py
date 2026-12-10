"""ข้อ 11 — 152 − 144 = 8 cm shorter (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 152, 'steps': [('-', 144)]}
ANSWER = 8
VARIANTS = [{'start': 160}, {'steps': [('-', 145)]}, {'start': 98, 'steps': [('-', 79)]}]


def solve(start=152, steps=[('-', 144)]):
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


def check(start=152, steps=[('-', 144)]):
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
