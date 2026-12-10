"""ข้อ 16 — 500 − 150 = 350 baht change (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 500, 'steps': [('-', 150)]}
ANSWER = 350
VARIANTS = [{'start': 1000}, {'steps': [('-', 151)]}, {'start': 100, 'steps': [('-', 65)]}]


def solve(start=500, steps=[('-', 150)]):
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


def check(start=500, steps=[('-', 150)]):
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
