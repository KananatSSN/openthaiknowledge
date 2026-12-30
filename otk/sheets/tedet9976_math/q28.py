"""ข้อ 28 — 00:00, 01:10, 02:50, 05:20, 10:01, 11:11, 12:51, 15:21, 20:05, 21:15 and 22:55.

``check`` mirrors the strokes; h is the number of hours of the clock."""
PARAMS = {'h': 24}
ANSWER = 11
VARIANTS = [{'h': 20}]


def solve(h=24):
    turn = {'0': '0', '1': '1', '2': '5', '5': '2', '8': '8'}
    return sum(all(c in turn for c in t) and ''.join(turn[c] for c in reversed(t)) == t for a in range(h) for b in range(60) for t in [f'{a:02d}{b:02d}'])


def check(h=24):
    strokes = ['abcdef', 'bc', 'abdeg', 'abcdg', 'bcfg', 'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg']
    swap = str.maketrans('bcef', 'fecb')
    mirror = {}
    for d, s in enumerate(strokes):
        m = 'bc' if d == 1 else ''.join(sorted(s.translate(swap)))
        if m in strokes:
            mirror[d] = strokes.index(m)
    count = 0
    for a in range(h):
        x, y = divmod(a, 10)
        if x in mirror and y in mirror:
            count += 10 * mirror[y] + mirror[x] < 60
    return count

