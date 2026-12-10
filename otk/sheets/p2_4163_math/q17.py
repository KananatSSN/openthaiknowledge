"""ข้อ 17 — 800 − 299 − 172 = 329 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 800, 'steps': [('-', 299), ('-', 172)]}
ANSWER = 329
VARIANTS = [{'start': 900}, {'steps': [('-', 299), ('-', 200)]}, {'start': 500, 'steps': [('-', 125), ('-', 75)]}]


def solve(start=800, steps=[('-', 299), ('-', 172)]):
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


def check(start=800, steps=[('-', 299), ('-', 172)]):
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
