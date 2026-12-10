"""ข้อ 6 — 28 kg at 250 baht is 7,000 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 28, 'steps': [('*', 250)]}
ANSWER = 7000
VARIANTS = [{'start': 35}, {'steps': [('*', 180)]}, {'start': 12, 'steps': [('*', 95)]}]


def solve(start=28, steps=[('*', 250)]):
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


def check(start=28, steps=[('*', 250)]):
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
