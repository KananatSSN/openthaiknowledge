"""ข้อ 16 — 17 − 10 = 7 pages left (option 1). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 17, 'steps': [('-', 10)]}
ANSWER = 7
VARIANTS = [{'start': 18}, {'steps': [('-', 9)]}, {'start': 20, 'steps': [('-', 11)]}]


def solve(start=17, steps=[('-', 10)]):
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


def check(start=17, steps=[('-', 10)]):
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
