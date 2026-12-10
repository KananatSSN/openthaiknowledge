"""ข้อ 9 — 529 + 256 = 785 baht spent (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 529, 'steps': [('+', 256)]}
ANSWER = 785
VARIANTS = [{'start': 600}, {'steps': [('+', 257)]}, {'start': 99, 'steps': [('+', 101)]}]


def solve(start=529, steps=[('+', 256)]):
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


def check(start=529, steps=[('+', 256)]):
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
