"""ข้อ 5 — 849,344 − 276,451 − 245,083 = 327,810 for เชียงใหม่ (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 849344, 'steps': [('-', 276451), ('-', 245083)]}
ANSWER = 327810
VARIANTS = [{'start': 900000}, {'steps': [('-', 300000), ('-', 245083)]}, {'start': 123456, 'steps': [('-', 23456), ('-', 50000)]}]


def solve(start=849344, steps=[('-', 276451), ('-', 245083)]):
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


def check(start=849344, steps=[('-', 276451), ('-', 245083)]):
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
