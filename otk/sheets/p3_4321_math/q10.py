"""ข้อ 10 — 9 bags of 97 is 873 sweets, shared by 3: 291 each (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 9, 'steps': [('*', 97), ('/', 3)]}
ANSWER = 291
VARIANTS = [{'start': 6}, {'steps': [('*', 85), ('/', 3)]}, {'start': 8, 'steps': [('*', 45), ('/', 4)]}]


def solve(start=9, steps=[('*', 97), ('/', 3)]):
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


def check(start=9, steps=[('*', 97), ('/', 3)]):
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
