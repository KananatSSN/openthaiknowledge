"""ข้อ 17 — 730 − 425 + 138 = 443 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 730, 'steps': [('-', 425), ('+', 138)]}
ANSWER = 443
VARIANTS = [{'start': 800}, {'steps': [('-', 425), ('+', 99)]}, {'start': 250, 'steps': [('-', 120), ('+', 45)]}]


def solve(start=730, steps=[('-', 425), ('+', 138)]):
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


def check(start=730, steps=[('-', 425), ('+', 138)]):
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
