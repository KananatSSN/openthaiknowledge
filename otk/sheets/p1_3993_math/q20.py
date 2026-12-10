"""ข้อ 20 — 46 − 13 = 33 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 46, 'steps': [('-', 13)]}
ANSWER = 33
VARIANTS = [{'start': 47}, {'steps': [('-', 14)]}, {'start': 41, 'steps': [('-', 10)]}]


def solve(start=46, steps=[('-', 13)]):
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


def check(start=46, steps=[('-', 13)]):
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
