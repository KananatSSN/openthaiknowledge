"""ข้อ 13 — (320 − 14) ÷ 51 = 6 pens each (option 2). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 320, 'steps': [('-', 14), ('/', 51)]}
ANSWER = 6
VARIANTS = [{'start': 371}, {'steps': [('-', 20), ('/', 50)]}, {'start': 100, 'steps': [('-', 4), ('/', 12)]}]


def solve(start=320, steps=[('-', 14), ('/', 51)]):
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


def check(start=320, steps=[('-', 14), ('/', 51)]):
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
