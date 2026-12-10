"""ข้อ 12 — 12 × 30 = 360 kg in 8-kg bags fill 45 bags (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12, 'steps': [('*', 30), ('/', 8)]}
ANSWER = 45
VARIANTS = [{'start': 16}, {'steps': [('*', 30), ('/', 6)]}, {'start': 9, 'steps': [('*', 20), ('/', 5)]}]


def solve(start=12, steps=[('*', 30), ('/', 8)]):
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


def check(start=12, steps=[('*', 30), ('/', 8)]):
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
