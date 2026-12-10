"""ข้อ 11 — 9 machines at 23,800 baht make 214,200 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 23800, 'steps': [('*', 9)]}
ANSWER = 214200
VARIANTS = [{'start': 25900}, {'steps': [('*', 12)]}, {'start': 1450, 'steps': [('*', 7)]}]


def solve(start=23800, steps=[('*', 9)]):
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


def check(start=23800, steps=[('*', 9)]):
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
