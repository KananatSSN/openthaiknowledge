"""ข้อ 5 — 64 kg at 60 baht make 3,840 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 64, 'steps': [('*', 60)]}
ANSWER = 3840
VARIANTS = [{'start': 75}, {'steps': [('*', 45)]}, {'start': 38, 'steps': [('*', 25)]}]


def solve(start=64, steps=[('*', 60)]):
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


def check(start=64, steps=[('*', 60)]):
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
