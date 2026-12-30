"""ข้อ 11 — 681 − 295.

``check`` turns the strokes; t is the text on the card."""
PARAMS = {'t': '562-189'}
ANSWER = 386
VARIANTS = [{'t': '892-156'}]


def solve(t='562-189'):
    turned = ''.join({'6': '9', '9': '6'}.get(c, c) for c in reversed(t))
    a, b = turned.split('-')
    return int(a) - int(b)


def check(t='562-189'):
    strokes = {'0': 'abcdef', '1': 'bc', '2': 'abdeg', '5': 'acdfg', '6': 'acdefg', '8': 'abcdefg', '9': 'abcdfg', '-': 'g'}
    half = str.maketrans('abcdef', 'defabc')
    name = {frozenset(v): k for k, v in strokes.items()}
    name[frozenset('ef')] = '1'
    value = [0, 0]
    side = 0
    for c in t[::-1]:
        new = name[frozenset(strokes[c].translate(half))]
        if new == '-':
            side = 1
        else:
            value[side] = 10 * value[side] + int(new)
    return value[0] - value[1]

