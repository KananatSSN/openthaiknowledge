"""ข้อ 17 — total less today's: 71 − 26 = 45 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 71, 'steps': [('-', 26)]}
ANSWER = 45
VARIANTS = [{'start': 73}, {'steps': [('-', 27)]}, {'start': 76, 'steps': [('-', 28)]}]


def solve(start=71, steps=[('-', 26)]):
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


def check(start=71, steps=[('-', 26)]):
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
