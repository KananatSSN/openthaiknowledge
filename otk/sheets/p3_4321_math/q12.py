"""ข้อ 12 — (52,500 + 28,500) − 38,500 = 42,500 baht (option 3). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 52500, 'steps': [('+', 28500), ('-', 38500)]}
ANSWER = 42500
VARIANTS = [{'start': 60000}, {'steps': [('+', 30000), ('-', 38500)]}, {'start': 1200, 'steps': [('+', 850), ('-', 975)]}]


def solve(start=52500, steps=[('+', 28500), ('-', 38500)]):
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


def check(start=52500, steps=[('+', 28500), ('-', 38500)]):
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
