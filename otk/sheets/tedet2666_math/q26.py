"""ข้อ 26 — 1 + 50 · 5.

``check`` adds figure by figure; s is the number of sticks."""
PARAMS = {'s': 251}
ANSWER = 50
VARIANTS = [{'s': 201}]


def solve(s=251):
    return (s - 1) // 5


def check(s=251):
    used, squares = 1, 0
    while used < s:
        used += 2                             # triangle on the last side
        used += 3                             # square on the triangle
        squares += 1
    return squares if used == s else None

