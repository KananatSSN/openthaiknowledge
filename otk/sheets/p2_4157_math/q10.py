"""ข้อ 10 — 745 − 518 = 227 baht more (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 745, 'steps': [('-', 518)]}
ANSWER = 227
VARIANTS = [{'start': 800}, {'steps': [('-', 519)]}, {'start': 299, 'steps': [('-', 145)]}]


def solve(start=745, steps=[('-', 518)]):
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


def check(start=745, steps=[('-', 518)]):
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
