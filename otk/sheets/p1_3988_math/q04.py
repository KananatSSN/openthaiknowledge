"""ข้อ 4 — 9 pieces of cake less 4 eaten: 9 − 4 = 5 (option 3). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 9, 'steps': [('-', 4)]}
ANSWER = 5
VARIANTS = [{'start': 10}, {'steps': [('-', 3)]}, {'start': 12, 'steps': [('-', 5)]}]


def solve(start=9, steps=[('-', 4)]):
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


def check(start=9, steps=[('-', 4)]):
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
