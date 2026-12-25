"""ข้อ 26 — 91 − 11 − 15 − 47 = 18 are in C only. (n(C) = 59 and the 20 are not needed.)

``check`` rebuilds the regions from n(C)."""
PARAMS = {'union': 91, 'a': 11, 'b': 15, 'three': 20, 'two': 47, 'C': 59}
ANSWER = 18
VARIANTS = [{'union': 95}, {'a': 5, 'C': 60}, {'two': 40, 'three': 10}]


def solve(union, a, b, three, two, C):
    return union - a - b - two


def check(union, a, b, three, two, C):
    out = []
    for only in range(C + 1):
        for ab in range(two - three + 1):                 # A and B but not C
            rest = two - three - ab                       # in C and exactly one other
            if only + rest + three == C and a + b + only + ab + rest + three == union:
                out.append(only)
    return out[0] if len(out) == 1 else None
