"""ข้อ 10 — 12,950 − 6,550 = 6,400 books (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12950, 'steps': [('-', 6550)]}
ANSWER = 6400
VARIANTS = [{'start': 15000}, {'steps': [('-', 7250)]}, {'start': 830, 'steps': [('-', 415)]}]


def solve(start=12950, steps=[('-', 6550)]):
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


def check(start=12950, steps=[('-', 6550)]):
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
