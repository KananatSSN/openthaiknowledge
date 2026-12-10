"""ข้อ 2 — a 5-baht pencil and a 3-baht eraser: 5 + 3 = 8 (option 3). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 5, 'steps': [('+', 3)]}
ANSWER = 8
VARIANTS = [{'start': 6}, {'steps': [('+', 4)]}, {'start': 9, 'steps': [('+', 5)]}]


def solve(start=5, steps=[('+', 3)]):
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


def check(start=5, steps=[('+', 3)]):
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
