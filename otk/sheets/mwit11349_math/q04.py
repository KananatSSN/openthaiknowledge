"""ข้อ 4 — the positive integers without a digit 0 (1…9, 11, 12, …), read off the printed start since the rule is not stated: the 2565th
is 3459 (9 + 81 + 729 = 819 numbers have at most three digits; 2565 − 819 = 1746 more four-digit ones, base-9 digits 2, 3, 4, 8 → 3459).

The answer is the term. ``solve`` uses bijective base 9; ``check`` counts up.
"""

PARAMS = {"n": 2565}
ANSWER = 3459
VARIANTS = [{"n": 9}, {"n": 100}, {"n": 819}]
NOTE = "The rule is not printed; read as the integers with no digit 0, which fits 1…9, 11, 12, 13, as the transcriber did."


def solve(n=2565):
    digits = []
    while n:
        n, r = divmod(n - 1, 9)
        digits.append(r + 1)
    return int("".join(map(str, reversed(digits))))


def check(n=2565):
    k, v = 0, 0
    while k < n:
        v += 1
        k += "0" not in str(v)
    return v
