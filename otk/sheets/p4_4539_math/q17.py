"""ข้อ 17 — (2,475,320 − 927,500) ÷ 2 = 773,910 kg for export (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2475320, 'steps': [('-', 927500), ('/', 2)]}
ANSWER = 773910
VARIANTS = [{'start': 2500000}, {'steps': [('-', 1000000), ('/', 2)]}, {'start': 98760, 'steps': [('-', 12340), ('/', 2)]}]


def solve(start=2475320, steps=[('-', 927500), ('/', 2)]):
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


def check(start=2475320, steps=[('-', 927500), ('/', 2)]):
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
