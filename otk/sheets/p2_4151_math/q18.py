"""ข้อ 18 — 125 + 125 − 95 = 155 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 125, 'steps': [('+', 125), ('-', 95)]}
ANSWER = 155
VARIANTS = [{'start': 150}, {'steps': [('+', 126), ('-', 95)]}, {'start': 40, 'steps': [('+', 35), ('-', 50)]}]


def solve(start=125, steps=[('+', 125), ('-', 95)]):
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


def check(start=125, steps=[('+', 125), ('-', 95)]):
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
