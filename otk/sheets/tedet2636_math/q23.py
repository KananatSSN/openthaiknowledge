"""ข้อ 23 — 0 + 21, 1 + 20, …, 10 + 11.

``check`` tries all pairs; s is the 21."""
PARAMS = {'s': 21}
ANSWER = 11
VARIANTS = [{'s': 15}]


def solve(s=21):
    return (s + 1) // 2


def check(s=21):
    return sum(a + b == s for a in range(26) for b in range(a + 1, 26))

