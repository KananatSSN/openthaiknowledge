"""ข้อ 9 — 180 − 123 = 57 litres more (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 180, 'steps': [('-', 123)]}
ANSWER = 57
VARIANTS = [{'start': 200}, {'steps': [('-', 124)]}, {'start': 75, 'steps': [('-', 48)]}]


def solve(start=180, steps=[('-', 123)]):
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


def check(start=180, steps=[('-', 123)]):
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
