"""ข้อ 2 — The child has 300 bones.

``check`` tries the adults; s is the 506."""
PARAMS = {'s': 506}
ANSWER = 350
VARIANTS = [{'s': 512}]


def solve(s=506):
    return (s + 94) // 2 + 50


def check(s=506):
    return next(a + 94 + 50 for a in range(s) if a + a + 94 == s)

