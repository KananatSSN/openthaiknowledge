"""ข้อ 14 — given away plus left: 6 + 2 = 8 (option 3). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 6, 'steps': [('+', 2)]}
ANSWER = 8
VARIANTS = [{'start': 7}, {'steps': [('+', 3)]}, {'start': 8, 'steps': [('+', 4)]}]


def solve(start=6, steps=[('+', 2)]):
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


def check(start=6, steps=[('+', 2)]):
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
