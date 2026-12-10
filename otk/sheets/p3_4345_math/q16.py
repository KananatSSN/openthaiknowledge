"""ข้อ 16 — 155 sweets in bags of 5 is 31 bags at 5 baht: 155 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 155, 'steps': [('/', 5), ('*', 5)]}
ANSWER = 155
VARIANTS = [{'start': 200}, {'steps': [('/', 31), ('*', 5)]}, {'start': 96, 'steps': [('/', 6), ('*', 7)]}]


def solve(start=155, steps=[('/', 5), ('*', 5)]):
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


def check(start=155, steps=[('/', 5), ('*', 5)]):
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
