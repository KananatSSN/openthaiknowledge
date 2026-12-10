"""ข้อ 15 — 153 kg at 27 baht make 4,131 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 153, 'steps': [('*', 27)]}
ANSWER = 4131
VARIANTS = [{'start': 200}, {'steps': [('*', 35)]}, {'start': 48, 'steps': [('*', 19)]}]


def solve(start=153, steps=[('*', 27)]):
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


def check(start=153, steps=[('*', 27)]):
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
