"""ข้อ 12 — 7,420 − 3,365 + 2,843 = 6,898 kg (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 7420, 'steps': [('-', 3365), ('+', 2843)]}
ANSWER = 6898
VARIANTS = [{'start': 8000}, {'steps': [('-', 4000), ('+', 2843)]}, {'start': 600, 'steps': [('-', 450), ('+', 125)]}]


def solve(start=7420, steps=[('-', 3365), ('+', 2843)]):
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


def check(start=7420, steps=[('-', 3365), ('+', 2843)]):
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
