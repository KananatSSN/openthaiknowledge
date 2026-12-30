"""ข้อ 18 — 831 and 1258.

``check`` flips and turns the strokes; n is the number of plates, from 1 on."""
PARAMS = {'n': 9}
ANSWER = 427
VARIANTS = [{'n': 7}]


def solve(n=9):
    flip = [d for d in (1, 3, 8) if d <= n]
    turn = [d for d in (1, 2, 5, 8) if d <= n]
    return abs(int(''.join(map(str, flip[::-1]))) - int(''.join(map(str, turn))))


def check(n=9):
    # strokes: a top, b and c right, d bottom, e and f left, g middle; 1 is a stroke in the middle of the plate
    strokes = {1: 'xy', 2: 'abdeg', 3: 'abcdg', 4: 'bcfg', 5: 'acdfg', 6: 'acdefg', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg'}
    flip = str.maketrans('abcdefgxy', 'dcbafegyx')
    turn = str.maketrans('abcdefgxy', 'defabcgyx')
    big = small = 0
    for d in range(n, 0, -1):
        if set(strokes[d].translate(flip)) == set(strokes[d]):
            big = 10 * big + d
    for d in range(1, n + 1):
        if set(strokes[d].translate(turn)) == set(strokes[d]):
            small = 10 * small + d
    return max(big, small) - min(big, small)

