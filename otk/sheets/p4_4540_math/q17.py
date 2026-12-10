"""ข้อ 17 — (42 × 15) − 36 = 594 marbles (option 3). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 42, 'steps': [('*', 15), ('-', 36)]}
ANSWER = 594
VARIANTS = [{'start': 50}, {'steps': [('*', 12), ('-', 36)]}, {'start': 20, 'steps': [('*', 9), ('-', 7)]}]


def solve(start=42, steps=[('*', 15), ('-', 36)]):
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


def check(start=42, steps=[('*', 15), ('-', 36)]):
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
