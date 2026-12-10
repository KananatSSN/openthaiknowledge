"""ข้อ 9 — 8,500 ÷ 5 = 1,700 baht each (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 8500, 'steps': [('/', 5)]}
ANSWER = 1700
VARIANTS = [{'start': 9600}, {'steps': [('/', 4)]}, {'start': 2700, 'steps': [('/', 6)]}]


def solve(start=8500, steps=[('/', 5)]):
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


def check(start=8500, steps=[('/', 5)]):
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
