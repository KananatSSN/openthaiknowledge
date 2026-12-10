"""ข้อ 10 — 495 × 65 = 32,175 kg (option 3). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 495, 'steps': [('*', 65)]}
ANSWER = 32175
VARIANTS = [{'start': 450}, {'steps': [('*', 56)]}, {'start': 120, 'steps': [('*', 25)]}]


def solve(start=495, steps=[('*', 65)]):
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


def check(start=495, steps=[('*', 65)]):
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
