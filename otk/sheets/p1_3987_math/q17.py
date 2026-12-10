"""ข้อ 17 — 17 − 9 = 8 (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 17, 'steps': [('-', 9)]}
ANSWER = 8
VARIANTS = [{'start': 18}, {'steps': [('-', 8)]}, {'start': 15, 'steps': [('-', 7)]}]


def solve(start=17, steps=[('-', 9)]):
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


def check(start=17, steps=[('-', 9)]):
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
