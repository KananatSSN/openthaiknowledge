"""ข้อ 13 — 42 × 35 = 1,470 kg, less 495 sold, leaves 975 kg (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 42, 'steps': [('*', 35), ('-', 495)]}
ANSWER = 975
VARIANTS = [{'start': 40}, {'steps': [('*', 35), ('-', 600)]}, {'start': 25, 'steps': [('*', 20), ('-', 135)]}]


def solve(start=42, steps=[('*', 35), ('-', 495)]):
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


def check(start=42, steps=[('*', 35), ('-', 495)]):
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
