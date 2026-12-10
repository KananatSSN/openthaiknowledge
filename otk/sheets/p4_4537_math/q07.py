"""ข้อ 7 — 135,670 − 124,150 = 11,520 baht left (option 2). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 135670, 'steps': [('-', 124150)]}
ANSWER = 11520
VARIANTS = [{'start': 140000}, {'steps': [('-', 98765)]}, {'start': 45000, 'steps': [('-', 12345)]}]


def solve(start=135670, steps=[('-', 124150)]):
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


def check(start=135670, steps=[('-', 124150)]):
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
