"""ข้อ 14 — M = {0, 2, 3}, so 0, 2, 3 are roots: c = 0, 4a + 2b = −8 and 9a + 3b = −27 give a = −5, b = 6 and the sum 1.

``check`` searches whole a, b, c; p is the coefficient 7."""
PARAMS = {'p': 7}
ANSWER = 1
VARIANTS = [{'p': 5}]


def solve(p=7):
    # 2a + b = 24 − 4p and 3a + b = 54 − 9p
    a = 30 - 5 * p
    return a + 24 - 4 * p - 2 * a


def check(p=7):
    M = [x for x in range(-20, 21) if 3 * x ** 3 - 15 * x * x + 18 * x == 0]
    assert len(M) == 3
    found = [a + b + c for a in range(-40, 41) for b in range(-40, 41) for c in (range(-5, 6))
             if all(x ** 5 - 5 * x ** 4 + p * x ** 3 + a * x * x + b * x + c == 0 for x in M)]
    assert len(found) == 1
    return found[0]
