"""ข้อ 10 — half of 6,300 is 3,150, over 7 days 450 baht a day (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 6300, 'steps': [('/', 2), ('/', 7)]}
ANSWER = 450
VARIANTS = [{'start': 8400}, {'steps': [('/', 2), ('/', 6)]}, {'start': 1800, 'steps': [('/', 2), ('/', 9)]}]


def solve(start=6300, steps=[('/', 2), ('/', 7)]):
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


def check(start=6300, steps=[('/', 2), ('/', 7)]):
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
