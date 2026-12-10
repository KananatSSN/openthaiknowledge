"""ข้อ 2 — 4 balls and 3 basketballs: 4 + 3 = 7 (option 2). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 4, 'steps': [('+', 3)]}
ANSWER = 7
VARIANTS = [{'start': 5}, {'steps': [('+', 2)]}, {'start': 7, 'steps': [('+', 4)]}]


def solve(start=4, steps=[('+', 3)]):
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


def check(start=4, steps=[('+', 3)]):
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
