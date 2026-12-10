"""ข้อ 5 — 1 m 40 cm = 140 cm; 140 − 80 = 60 cm (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 140, 'steps': [('-', 80)]}
ANSWER = 60
VARIANTS = [{'start': 150}, {'steps': [('-', 95)]}, {'start': 200, 'steps': [('-', 125)]}]


def solve(start=140, steps=[('-', 80)]):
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


def check(start=140, steps=[('-', 80)]):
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
