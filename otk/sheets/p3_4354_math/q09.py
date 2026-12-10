"""ข้อ 9 — 81,293 − 43,657 = 37,636 women (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 81293, 'steps': [('-', 43657)]}
ANSWER = 37636
VARIANTS = [{'start': 90000}, {'steps': [('-', 45678)]}, {'start': 6050, 'steps': [('-', 2987)]}]


def solve(start=81293, steps=[('-', 43657)]):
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


def check(start=81293, steps=[('-', 43657)]):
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
