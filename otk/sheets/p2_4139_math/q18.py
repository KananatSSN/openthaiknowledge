"""ข้อ 18 — 300 − 135 − 142 = 23 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 300, 'steps': [('-', 135), ('-', 142)]}
ANSWER = 23
VARIANTS = [{'start': 400}, {'steps': [('-', 200), ('-', 142)]}, {'start': 150, 'steps': [('-', 45), ('-', 60)]}]


def solve(start=300, steps=[('-', 135), ('-', 142)]):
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


def check(start=300, steps=[('-', 135), ('-', 142)]):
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
