"""ข้อ 10 — 1 litre = 1,000 ml, and 1,000 − 250 = 750 ml (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1000, 'steps': [('-', 250)]}
ANSWER = 750
VARIANTS = [{'start': 2000}, {'steps': [('-', 330)]}, {'start': 1500, 'steps': [('-', 600)]}]


def solve(start=1000, steps=[('-', 250)]):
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


def check(start=1000, steps=[('-', 250)]):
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
