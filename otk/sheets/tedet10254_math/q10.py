"""ข้อ 10 — 750, 889, 943, 847.

``check`` adds everything at the end; s is the first balance."""
PARAMS = {'s': 925}
ANSWER = 847
VARIANTS = [{'s': 935}]


def solve(s=925):
    for x in (-175, 139, 54, -96):
        s += x
    return s


def check(s=925):
    return s + (139 + 54) - (175 + 96)

