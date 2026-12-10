"""ข้อ 8 — 5 bags at 14,350 baht is 71,750 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 14350, 'steps': [('*', 5)]}
ANSWER = 71750
VARIANTS = [{'start': 12900}, {'steps': [('*', 7)]}, {'start': 2499, 'steps': [('*', 4)]}]


def solve(start=14350, steps=[('*', 5)]):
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


def check(start=14350, steps=[('*', 5)]):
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
