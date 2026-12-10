"""ข้อ 13 — 5,875 + 3,642 − 1,280 = 8,237 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 5875, 'steps': [('+', 3642), ('-', 1280)]}
ANSWER = 8237
VARIANTS = [{'start': 6000}, {'steps': [('+', 3642), ('-', 2500)]}, {'start': 120, 'steps': [('+', 80), ('-', 55)]}]


def solve(start=5875, steps=[('+', 3642), ('-', 1280)]):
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


def check(start=5875, steps=[('+', 3642), ('-', 1280)]):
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
