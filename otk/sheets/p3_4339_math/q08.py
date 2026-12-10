"""ข้อ 8 — 1,200 + 650 = 1,850 ml (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1200, 'steps': [('+', 650)]}
ANSWER = 1850
VARIANTS = [{'start': 950}, {'steps': [('+', 1250)]}, {'start': 330, 'steps': [('+', 670)]}]


def solve(start=1200, steps=[('+', 650)]):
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


def check(start=1200, steps=[('+', 650)]):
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
