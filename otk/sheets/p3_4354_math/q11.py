"""ข้อ 11 — 35,570 − 13,260 − 12,550 = 9,760 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 35570, 'steps': [('-', 13260), ('-', 12550)]}
ANSWER = 9760
VARIANTS = [{'start': 40000}, {'steps': [('-', 13260), ('-', 15000)]}, {'start': 900, 'steps': [('-', 250), ('-', 375)]}]


def solve(start=35570, steps=[('-', 13260), ('-', 12550)]):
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


def check(start=35570, steps=[('-', 13260), ('-', 12550)]):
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
