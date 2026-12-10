"""ข้อ 1.14 — as sixth powers: A = 243⁶, B = 625⁶, C = 343⁶, D = 81⁶, E = 11⁶, so B > C > A > D > E (option 3).

The answer is the order as letters. ``check`` compares the integers."""

PARAMS = {'nums': (('A', 3, 30), ('B', 5, 24), ('C', 7, 18), ('D', 9, 12), ('E', 11, 6))}
ANSWER = "BCADE"
VARIANTS = [{'nums': (('A', 3, 30), ('B', 5, 24), ('C', 7, 18))}, {'nums': (('A', 2, 30), ('B', 5, 12), ('E', 11, 6))}, {'nums': (('D', 9, 12), ('E', 11, 6))}]


def solve(nums=(('A', 3, 30), ('B', 5, 24), ('C', 7, 18), ('D', 9, 12), ('E', 11, 6))):
    import math
    return "".join(n for n, b, e in sorted(nums, key=lambda t: -t[2] * math.log(t[1])))


def check(nums=(('A', 3, 30), ('B', 5, 24), ('C', 7, 18), ('D', 9, 12), ('E', 11, 6))):
    return "".join(n for n, b, e in sorted(nums, key=lambda t: t[1] ** t[2], reverse=True))
