"""ข้อ 9 — 24 kg × 9 baht = 216 baht buys 216 ÷ 3 = 72 bags of salt (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 24, 'steps': [('*', 9), ('/', 3)]}
ANSWER = 72
VARIANTS = [{'start': 30}, {'steps': [('*', 9), ('/', 4)]}, {'start': 15, 'steps': [('*', 8), ('/', 6)]}]


def solve(start=24, steps=[('*', 9), ('/', 3)]):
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


def check(start=24, steps=[('*', 9), ('/', 3)]):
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
