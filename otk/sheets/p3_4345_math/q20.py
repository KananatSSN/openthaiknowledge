"""ข้อ 20 — 25 packs of 24 magazines at 8 baht make 4,800 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 25, 'steps': [('*', 24), ('*', 8)]}
ANSWER = 4800
VARIANTS = [{'start': 30}, {'steps': [('*', 12), ('*', 8)]}, {'start': 6, 'steps': [('*', 15), ('*', 9)]}]


def solve(start=25, steps=[('*', 24), ('*', 8)]):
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


def check(start=25, steps=[('*', 24), ('*', 8)]):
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
