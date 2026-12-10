"""ข้อ 17 — 445 sold + 125 left = 570 kg at first (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 445, 'steps': [('+', 125)]}
ANSWER = 570
VARIANTS = [{'start': 500}, {'steps': [('+', 126)]}, {'start': 99, 'steps': [('+', 56)]}]


def solve(start=445, steps=[('+', 125)]):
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


def check(start=445, steps=[('+', 125)]):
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
