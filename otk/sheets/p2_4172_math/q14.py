"""ข้อ 14 — 280 − 50 = 230 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 280, 'steps': [('-', 50)]}
ANSWER = 230
VARIANTS = [{'start': 317}, {'steps': [('-', 61)]}, {'start': 380, 'steps': [('-', 41)]}]


def solve(start=280, steps=[('-', 50)]):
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


def check(start=280, steps=[('-', 50)]):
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
