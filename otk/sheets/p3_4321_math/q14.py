"""ข้อ 14 — 21,578 − 3,651 + 4,867 = 22,794 books (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 21578, 'steps': [('-', 3651), ('+', 4867)]}
ANSWER = 22794
VARIANTS = [{'start': 25000}, {'steps': [('-', 4000), ('+', 4867)]}, {'start': 1234, 'steps': [('-', 567), ('+', 890)]}]


def solve(start=21578, steps=[('-', 3651), ('+', 4867)]):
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


def check(start=21578, steps=[('-', 3651), ('+', 4867)]):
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
