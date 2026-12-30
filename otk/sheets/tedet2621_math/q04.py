"""ข้อ 4 — 18, 54 and 108.

``check`` replaces the signs step by step; s is the 9."""
PARAMS = {'s': 9}
ANSWER = 108
VARIANTS = [{'s': 7}]


def solve(s=9):
    circle = s + s
    diamond = circle + circle + circle
    return diamond + diamond


def check(s=9):
    signs = ['star']
    rule = {'star': ['diamond'] * 2, 'diamond': ['circle'] * 3, 'circle': ['square'] * 2}
    while signs[0] in rule:
        signs = [t for w in signs for t in rule[w]]
    return len(signs) * s

