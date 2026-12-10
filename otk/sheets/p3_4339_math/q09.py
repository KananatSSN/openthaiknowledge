"""ข้อ 9 — 7,500 − 5,000 = 2,500 ml less (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 7500, 'steps': [('-', 5000)]}
ANSWER = 2500
VARIANTS = [{'start': 8250}, {'steps': [('-', 4750)]}, {'start': 1200, 'steps': [('-', 875)]}]


def solve(start=7500, steps=[('-', 5000)]):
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


def check(start=7500, steps=[('-', 5000)]):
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
