"""ข้อ 24 — A = 8, B = 7, C = 2, D = 10 and E = 9.

``check`` tries the numbers; s is the 11."""
PARAMS = {'s': 11}
ANSWER = 90
VARIANTS = [{'s': 13}]


def solve(s=11):
    a = 23 - 15
    b = 15 - a
    c = (s - b) // 2
    return (a + c) * (b + c)


def check(s=11):
    for a in range(24):
        for b in range(24):
            for c in range(24):
                if a + a + b == 23 and b + c + c == s and a + b == 15:
                    return (a + c) * (b + c)
    return None

