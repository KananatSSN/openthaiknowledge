"""ข้อ 20 — 5,320 − 2 × 1,700 = 1,920 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 5320, 'steps': [('-', 1700), ('-', 1700)]}
ANSWER = 1920
VARIANTS = [{'start': 6000}, {'steps': [('-', 1500), ('-', 1500)]}, {'start': 4000, 'steps': [('-', 1250), ('-', 1250), ('-', 1250)]}]


def solve(start=5320, steps=[('-', 1700), ('-', 1700)]):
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


def check(start=5320, steps=[('-', 1700), ('-', 1700)]):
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
