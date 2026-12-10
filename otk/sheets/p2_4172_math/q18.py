"""ข้อ 18 — 250 − 15 = 235 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 250, 'steps': [('-', 15)]}
ANSWER = 235
VARIANTS = [{'start': 287}, {'steps': [('-', 26)]}, {'start': 350, 'steps': [('-', 6)]}]


def solve(start=250, steps=[('-', 15)]):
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


def check(start=250, steps=[('-', 15)]):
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
