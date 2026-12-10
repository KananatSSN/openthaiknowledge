"""ข้อ 5 — 395,000 − 258,900 = 136,100 baht profit (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 395000, 'steps': [('-', 258900)]}
ANSWER = 136100
VARIANTS = [{'start': 420000}, {'steps': [('-', 199999)]}, {'start': 88000, 'steps': [('-', 61250)]}]


def solve(start=395000, steps=[('-', 258900)]):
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


def check(start=395000, steps=[('-', 258900)]):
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
