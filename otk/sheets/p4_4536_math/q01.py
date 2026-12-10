"""ข้อ 1 — 1,520,800 − 307,500 = 1,213,300 more visitors (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1520800, 'steps': [('-', 307500)]}
ANSWER = 1213300
VARIANTS = [{'start': 1600000}, {'steps': [('-', 250250)]}, {'start': 98000, 'steps': [('-', 45678)]}]


def solve(start=1520800, steps=[('-', 307500)]):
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


def check(start=1520800, steps=[('-', 307500)]):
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
