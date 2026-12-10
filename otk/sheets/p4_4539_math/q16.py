"""ข้อ 16 — 213 baht a month for 12 months for 2 people is 5,112 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 213, 'steps': [('*', 12), ('*', 2)]}
ANSWER = 5112
VARIANTS = [{'start': 250}, {'steps': [('*', 12), ('*', 3)]}, {'start': 85, 'steps': [('*', 6), ('*', 4)]}]


def solve(start=213, steps=[('*', 12), ('*', 2)]):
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


def check(start=213, steps=[('*', 12), ('*', 2)]):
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
