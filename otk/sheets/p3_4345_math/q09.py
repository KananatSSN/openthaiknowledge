"""ข้อ 9 — half a year is 6 months: 9,894 ÷ 6 = 1,649 baht a month (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 9894, 'steps': [('/', 6)]}
ANSWER = 1649
VARIANTS = [{'start': 10200}, {'steps': [('/', 3)]}, {'start': 4410, 'steps': [('/', 9)]}]


def solve(start=9894, steps=[('/', 6)]):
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


def check(start=9894, steps=[('/', 6)]):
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
