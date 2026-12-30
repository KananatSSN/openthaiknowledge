"""ข้อ 15 — A is neither highest nor lowest: 34.87 − 25.75 = 9.12.

``check`` tries every A; t is 100 times the final score."""
PARAMS = {'t': 3487}
ANSWER = 912
VARIANTS = [{'t': 3460}]


def solve(t=3487):
    return t - 832 - 854 - 889


def check(t=3487):
    out = []
    for A in range(0, 1001):
        marks = sorted((832, A, 798, 854, 920, 889))
        if sum(marks[1:-1]) == t:
            out.append(A)
    return out[0] if len(out) == 1 else None

