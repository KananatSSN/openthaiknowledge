"""ข้อ 30 — Eve's 6th floor, Eva 10 higher (16th), Everlyn 2 lower: 14th floor (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 6, 'steps': [('+', 10), ('-', 2)]}
ANSWER = 14
VARIANTS = [{'start': 3}, {'steps': [('+', 12), ('-', 5)]}, {'start': 1, 'steps': [('+', 4), ('-', 3)]}]


def solve(start=6, steps=[('+', 10), ('-', 2)]):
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


def check(start=6, steps=[('+', 10), ('-', 2)]):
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
