"""ข้อ 8 — 0, 1, 3 and 8.

``check`` draws the digits as pictures and folds them; s lists the bars of the digits (a top, b and c right, d bottom, e and f left, g middle)."""
PARAMS = {'s': ('abcdef', 'bc', 'abdeg', 'abcdg', 'bcfg', 'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg')}
ANSWER = 4
VARIANTS = [{'s': ('abcdef', 'bc', 'abdeg', 'abcg', 'bcfg', 'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg')}]


def solve(s=('abcdef', 'bc', 'abdeg', 'abcdg', 'bcfg', 'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg')):
    level = str.maketrans('adbcef', 'dacbfe')
    upright = str.maketrans('bfce', 'fbec')
    return sum(set(t) in (set(t.translate(level)), set(t.translate(upright))) for t in s)


def check(s=('abcdef', 'bc', 'abdeg', 'abcdg', 'bcfg', 'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg')):
    place = {'a': ((0, 1),), 'b': ((1, 2),), 'c': ((3, 2),), 'd': ((4, 1),), 'e': ((3, 0),), 'f': ((1, 0),), 'g': ((2, 1),)}
    total = 0
    for t in s:
        picture = [[any((r, c) in place[x] for x in t) for c in range(3)] for r in range(5)]
        total += picture == picture[::-1] or picture == [row[::-1] for row in picture]
    return total

